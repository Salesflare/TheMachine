---
title: Gmail
area: connections
summary: Liest deine E-Mails und verfasst Antworten in deinem Stil. E-Mails werden erst gesendet, nachdem du sie freigegeben hast.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 4ed5381c46e23c62
---
## Was sie liest

Alle deine E-Mails: Beim Verbinden die letzten 7 Tage, danach alle neuen, eingehenden und gesendeten E-Mails. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch gesendete E-Mails zählen, damit sie lernt, wie du schreibst und was du versprochen hast.

E-Mails, die du über einen „Senden als“-Alias empfängst, zeigen den Alias als Absender. Wenn Gmail eine E-Mail von diesem Alias als gesendet markiert, wird sie als deine angezeigt.

Werbeaktionen, Newsletter sowie E-Mails aus den Kategorien Updates und Foren werden zunächst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine davon wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Nichts wird ungesehen übergangen.

Eine Emoji-Reaktion aus Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, nicht als eigene E-Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Was sie senden kann

Eine E-Mail aus einer Aufgabe, und erst nachdem du sie freigegeben hast. **Ausführen** erstellt einen Entwurf. Mit **Prüfen und senden** öffnest du ihn und kannst ihn bearbeiten. Gesendet wird erst, wenn du auf **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Mit deiner eigenen App auf deinem eigenen Computer ist die Anmeldung zunächst schreibgeschützt. Das Senden musst du selbst hinzufügen.

Unter **Von** findest du beim Prüfen eine kleine Auswahlliste, wenn Gmail für dieses Postfach das Senden über einen deiner Aliasse erlaubt (einen, der in den Einstellungen unter [Deine Adressen](settings.md#your-addresses) mit **Meine** markiert ist). Eine Antwort auf eine E-Mail, die an diesen Alias gesendet wurde, wird von diesem Alias aus erstellt. Neue E-Mails werden von deiner Postfachadresse aus erstellt. Unmittelbar vor dem Senden wird Gmail erneut gefragt. Bestätigt Gmail die Adresse nicht, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, in dem die E-Mail eingegangen ist, steht das in der Aufgabe, bevor du sendest. Die Antwort landet trotzdem im Thread der Person.

Nachdem eine Antwort gesendet wurde, wird ihr Thread für ein paar Tage mit dem Label „Zurückgestellt“ aus deinem Posteingang verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach erscheint er wieder, oder früher, wenn jemand antwortet. Er bleibt nie länger als bis zum Fälligkeitsdatum der Aufgabe verschoben: Am Arbeitstag davor ist er wieder da. Ist die Aufgabe heute fällig, bleibt er im Posteingang. Beim Prüfen erfährst du das, bevor du sendest. Das gilt für dein Postfach: Eine Antwort, die die Arbeit nur verspricht, lässt die Aufgabe offen.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare als Anbieter von The Machine angezeigt.
3. Gmail und Google Calendar werden zusammen verbunden.

Wenn du dich mit Google angemeldet und auf dieser Seite den Zugriff auf Gmail und Calendar erlaubt hast, werden sie automatisch verbunden. Gesendet wird nur, wenn du auf **Senden** drückst.

Oder im Dashboard: Öffne **Verbindungen**, wähle **E-Mail**, dann Gmail und drücke auf **Mit Google anmelden**. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail.
2. Drücke auf **Mit Google anmelden** und melde dich im neuen Tab an. Gmail und Google Calendar werden zusammen verbunden.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Calendar für dieselbe Adresse wird ebenfalls verbunden.

Ein Google-Workspace-Admin muss die App möglicherweise zuerst in der Admin-Konsole zulassen.

## Entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Gmail und Calendar werden für diese Adresse getrennt und deine Machine vergisst die Anmeldung. Bei deinen anderen Machines bleibt ihre Anmeldung bestehen. Über **Trennen ↗** unter „Verbindungen“ gelangst du im Dashboard dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle Gmail und dann **Details** und drücke auf **Trennen**. Die Machine hört auf, E-Mails zu lesen. Was sie bereits eingelesen hat, bleibt erhalten. Wenn kein anderer Dienst diese Google-Anmeldung verwendet, vergisst sie die Anmeldung. Bei deinen anderen Machines bleibt ihre Anmeldung bestehen.

## In Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (Anmelden mit Google oder gehostet) oder deine eigene App.
