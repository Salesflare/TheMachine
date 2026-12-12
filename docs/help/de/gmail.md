---
title: Gmail
area: connections
summary: Liest deine Mails und formuliert Antworten in deinem Stil. Eine E-Mail wird erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 267a128db9a7acef
---
## Was gelesen wird

Alle deine Mails: die letzten 7 Tage ab dem Zeitpunkt der Verbindung und danach alle neuen ein- und ausgehenden Mails. Neue Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch gesendete Mails zählen dazu. So lernt sie, wie du schreibst und was du versprochen hast.

Mails, die du über einen Sendealias empfängst, zeigen den Alias als Absender. Wenn Gmail Mails von diesem Alias als gesendet markiert, werden sie als deine angezeigt.

Werbung, Newsletter sowie Mails aus den Kategorien Updates und Foren werden zuerst kurz überflogen: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Nichts bleibt ungesehen.

Eine Emoji-Reaktion in Gmail wird als kleines Emoji unter der Mail angezeigt, auf die sie sich bezieht, nicht als eigene Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Was gesendet werden kann

Eine E-Mail aus einer Aufgabe, und erst nachdem du sie freigegeben hast. **Ausführen** erstellt einen Entwurf. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Mit deiner eigenen App auf deinem eigenen Computer ist die Anmeldung zunächst nur lesend. Das Senden musst du selbst hinzufügen.

Unter **Von** wird eine kleine Auswahl angezeigt, wenn Gmail für dieses Postfach das Senden über einen deiner Aliasse erlaubt (einer davon ist in den Einstellungen als **Meine** markiert, [Deine Adressen](settings.md#your-addresses)). Eine Antwort auf eine Mail, die an diesen Alias ging, wird von dort aus begonnen. Neue Mails werden von deiner Postfachadresse aus begonnen. Unmittelbar vor dem Senden wird Gmail erneut gefragt. Wenn Gmail die Adresse nicht bestätigt, wird nichts gesendet.

Eine Antwort landet im Thread der Mail, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die Mail geschickt wurde, steht das vor dem Senden in der Aufgabe. Die Antwort landet trotzdem im Thread der ursprünglichen Mail.

Nachdem eine Antwort gesendet wurde, verlässt ihr Thread für ein paar Tage (3, sofern in der Aufgabe nichts anderes steht) deinen Posteingang und wird mit dem Label „Zurückgestellt“ versehen. Danach kommt er zurück oder früher, wenn jemand antwortet. Er bleibt nie über die Frist der Aufgabe hinaus zurückgestellt: Am Arbeitstag davor ist er wieder da, und wenn er heute fällig ist, bleibt er im Posteingang. Darauf weist die Prüfung vor dem Senden hin. Das gilt für dein Postfach: Eine Antwort, die nur die Arbeit verspricht, lässt die Aufgabe offen.

Reagiere von hier aus einmal auf eine direkte E-Mail von einer persönlichen Gmail-Adresse an deine Adresse, wenn deine Verbindung senden kann. Gmail sendet die Reaktion als Antwort. Nach der Zustellung kann sie nicht zurückgenommen werden. Für Gruppenmails, Blindkopien und geschützte Mails wird keine Auswahl angezeigt.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **Mail und Kalender** auf **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare als Anbieter von The Machine genannt.
3. Gmail und Google Calendar werden gemeinsam verbunden.

Wenn du dich mit Google angemeldet und auf dieser Seite den Zugriff auf Gmail und Calendar erlaubt hast, werden sie automatisch verbunden. Gesendet wird nur, wenn du auf „Senden“ drückst.

Oder im Dashboard: **Verbindungen**, **E-Mail**, wähle Gmail aus und drücke **Mit Google anmelden**. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem er [mit deinem Konto gekoppelt wurde](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Drücke **Mit Google anmelden** und melde dich im geöffneten Tab an. Gmail und Google Calendar werden gemeinsam verbunden.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Calendar für dieselbe Adresse wird ebenfalls verbunden.

Möglicherweise muss ein Google Workspace-Admin die App zuerst in der Admin-Konsole zulassen.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Gmail und Calendar werden für diese Adresse getrennt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Anmeldung. Über **Trennen ↗** unter Verbindungen im Dashboard gelangst du dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann Gmail, **Details** und drücke **Trennen**. Die Mails werden nicht mehr gelesen. Bereits abgerufene Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung nutzt, wird sie vergessen. Deine anderen Machines behalten ihre Anmeldung.

## App bei Google deinstallieren

Öffne in deinem Google-Konto den Bereich „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (Mit Google anmelden oder gehostet) oder deine eigene App.
