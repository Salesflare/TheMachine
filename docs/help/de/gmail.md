---
title: Gmail
area: connections
summary: Liest deine E-Mails und verfasst Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e7ded62932a048af
---
## Was gelesen wird

Alle deine E-Mails: die letzten 7 Tage, wenn du Gmail verbindest, danach alle neuen ein- und ausgehenden E-Mails. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch gesendete E-Mails werden berücksichtigt, damit sie lernt, wie du schreibst und was du versprochen hast.

E-Mails aus den Kategorien Werbung, Newsletter, Updates und Foren werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine E-Mail bleibt ungesehen.

## Was gesendet werden kann

Eine E-Mail zu einer Aufgabe, und erst, nachdem du sie freigegeben hast. Mit **Ausführen** wird ein Entwurf vorbereitet. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Mit deiner eigenen App auf deinem eigenen Computer ist der Zugriff zunächst nur lesend, bis du das Senden selbst hinzufügst.

**Von** in der Prüfung ist ein kleines Auswahlmenü, wenn Gmail erlaubt, dass dieses Postfach E-Mails als Alias deiner Adresse sendet. Ein Alias ist in den Einstellungen mit **Meine** markiert: [Deine Adressen](settings.md#your-addresses). Eine Antwort auf eine E-Mail, die an diesen Alias ging, wird von dort aus gesendet. Neue E-Mails werden von der Adresse deines Postfachs gesendet. Unmittelbar vor dem Senden wird Gmail erneut gefragt. Bestätigt Gmail die Adresse nicht, wird nichts gesendet.

Eine Antwort landet im Thread der E-Mail, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die E-Mail ging, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread der E-Mail.

Nach dem Senden einer Antwort wird der Thread für einige Tage mit dem Label „Zurückgestellt“ aus deinem Posteingang entfernt (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach erscheint er wieder, oder früher, wenn jemand antwortet. Er bleibt nie über die Frist der Aufgabe hinaus entfernt: Am Arbeitstag davor ist er wieder da. Wenn die Aufgabe heute fällig ist, bleibt er in deinem Posteingang. Bei der Prüfung wirst du vor dem Senden darauf hingewiesen. Das ist dein Postfach: Eine Antwort, die die Arbeit nur verspricht, lässt die Aufgabe offen.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf dem Bildschirm von Google wird Salesflare als Anbieter angezeigt, das Unternehmen hinter The Machine.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Hast du dich mit Google registriert und auf diesem Bildschirm den Zugriff auf Gmail und Kalender erlaubt? Dann werden sie automatisch verbunden. Gesendet wird erst, wenn du auf „Senden“ drückst.

Oder im Dashboard: **Verbindungen**, **E-Mail**, wähle Gmail aus und drücke auf **Mit Google anmelden**. Wenn du fertig bist, kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Drücke auf **Mit Google anmelden** und melde dich im Tab an, der sich öffnet. Gmail und Google Kalender werden gemeinsam verbunden.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google OAuth-Client verwendest: Öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Ein Google Workspace-Administrator muss die App möglicherweise zuerst in der Admin-Konsole zulassen.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Kalender für diese Adresse getrennt und deine Machine vergisst die Anmeldedaten. Deine anderen Machines behalten ihre Verbindungen. Über **Trennen ↗** bei „Verbindungen“ gelangst du im Dashboard dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann Gmail und **Details**, und drücke auf **Trennen**. Die E-Mails werden dann nicht mehr gelesen. Bereits übertragene Inhalte bleiben erhalten. Wenn nichts anderes diese Google-Anmeldung verwendet, wird sie vergessen. Deine anderen Machines behalten ihre Verbindungen.

## Auf Google deinstallieren

Öffne in deinem Google-Konto den Bereich „Sicherheit“, dann „Verbindungen zu Drittanbieter-Apps und -Diensten“, und entferne Salesflare (Mit Google anmelden oder gehostet) oder deine eigene App.
