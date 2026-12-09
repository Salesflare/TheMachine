---
title: Gmail
area: connections
summary: Liest deine E-Mails und verfasst Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: 49def3a68bd6bd92
---
## Was gelesen wird

Alle deine E-Mails: die letzten 7 Tage ab dem Zeitpunkt der Verbindung und danach alle neuen, eingehenden wie ausgehenden. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch deine gesendeten E-Mails zählen. So lernt sie, wie du schreibst und was du versprochen hast.

Werbung, Newsletter, Updates und Foren werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine E-Mail bleibt ungeprüft.

Eine Emoji-Reaktion aus Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, nicht als eigene E-Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Was gesendet werden kann

Eine E-Mail zu einer Aufgabe, und erst nachdem du sie freigegeben hast. **Ausführen** erstellt einen Entwurf. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du auf **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Bei deiner eigenen App auf deinem eigenen Computer ist die Anmeldung zunächst nur leseberechtigt. Senden kannst du erst, wenn du es selbst hinzufügst.

**Von** ist in der Prüfung eine kleine Auswahlliste, wenn Gmail für dieses Postfach den Versand über eine deiner Alias-Adressen erlaubt (eine davon ist in den Einstellungen unter [Deine Adressen](settings.md#your-addresses) mit **Meine** gekennzeichnet). Eine Antwort auf eine E-Mail, die an diesen Alias geschickt wurde, wird von dort gesendet. Neue E-Mails werden von deiner Postfachadresse gesendet. Direkt vor dem Senden wird Gmail noch einmal gefragt. Bestätigt Gmail die Adresse nicht, wird nichts gesendet.

Eine Antwort erscheint im Thread der E-Mail, auf die du antwortest. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die E-Mail geschickt wurde, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort erscheint trotzdem im Thread der E-Mail.

Nach dem Senden einer Antwort wird der Thread für ein paar Tage (3, sofern in der Aufgabe nichts anderes steht) mit dem Label „Zurückgestellt“ aus deinem Posteingang entfernt. Danach erscheint er wieder oder früher, wenn jemand antwortet. Er bleibt nie über den Fälligkeitstermin der Aufgabe hinaus ausgeblendet: Am vorherigen Werktag erscheint er wieder. Ist die Aufgabe heute fällig, bleibt er in deinem Posteingang. Die Prüfung weist dich vor dem Senden darauf hin. Das gilt für dein Postfach: Wenn eine Antwort nur verspricht, die Arbeit zu erledigen, bleibt die Aufgabe offen.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Wähle unter **E-Mail und Kalender** **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare als Anbieter von The Machine angezeigt.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Hast du dich mit Google angemeldet und Gmail sowie Kalender auf dieser Seite freigegeben? Dann werden sie automatisch verbunden. E-Mails werden nur gesendet, wenn du auf **Senden** drückst.

Oder im Dashboard: Öffne **Verbindungen**, wähle **E-Mail**, dann Gmail und drücke **Mit Google anmelden**. Wenn du fertig bist, kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem er [mit deinem Konto gekoppelt wurde](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail.
2. Drücke **Mit Google anmelden** und melde dich im neu geöffneten Tab an. Gmail und Google Kalender werden gemeinsam verbunden.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Ein Google-Workspace-Admin muss die App möglicherweise zuerst in der Admin-Konsole freigeben.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse **Trennen**. Gmail und Kalender werden für diese Adresse entfernt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Anmeldungen. Über **Trennen ↗** unter „Verbindungen“ gelangst du im Dashboard dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann Gmail und **Details**, und drücke anschließend **Trennen**. Die E-Mails werden nicht mehr gelesen. Bereits importierte Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung nutzt, wird sie vergessen. Deine anderen Machines behalten ihre Anmeldungen.

## Bei Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (bei „Mit Google anmelden“ oder der gehosteten Version) oder deine eigene App.
