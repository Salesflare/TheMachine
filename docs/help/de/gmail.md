---
title: Gmail
area: connections
summary: Liest deine E-Mails und erstellt Antwortentwürfe in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, google_api.py, next_actions.py, attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: e1941700fbd0e372
---
## Was sie liest

Alle deine E-Mails: die der letzten 7 Tage, wenn du sie verbindest, und danach alle neuen, eingehenden und ausgehenden. Neue E-Mails erreichen deine Machine in etwa einer Minute. Auch von dir gesendete E-Mails zählen dazu. So lernt sie, wie du schreibst und was du versprochen hast.

E-Mails, die du über einen Sendealias empfängst, zeigen den Alias als Absender. Wenn Gmail eine E-Mail von diesem Alias als gesendet markiert, wird sie als deine angezeigt.

Werbung, Newsletter sowie E-Mails aus den Kategorien „Updates“ und „Foren“ werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine E-Mail bleibt ungesehen.

Eine Emoji-Reaktion in Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, und nicht als eigene E-Mail. Darauf muss nie geantwortet werden, und daraus wird nie eine Aufgabe.

## Dateien in deinen E-Mails

Deine Machine speichert auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind. Sie speichert ihn in Abschnitten und vermerkt, woher jeder Abschnitt stammt: von einer Seite, einer Überschrift, den Zellen eines Tabellenblatts oder einer Folie. Die Arbeit an einer Aufgabe, „Fragen“ und eine verbundene KI mit aktivierten **Nachrichten** erhalten dann den passenden Abschnitt mit dem Dateinamen und der E-Mail, an die die Datei angehängt war.

- Eine Datei ist Wissen, aber für sich allein nie eine Aufgabe.
- Sie gehört zu ihrer E-Mail: Sie hat dieselbe Kategorie „Arbeit“ oder „Privat“ (ein privater Thread in einem geschäftlichen Postfach bleibt privat), unterliegt denselben Regeln und wird entfernt, wenn die E-Mail entfernt wird. Wenn der Nachrichtenschutz aktiviert ist, wird sie verschlüsselt.
- Dieselbe Datei wird nur einmal gelesen, auch wenn sie in mehreren E-Mails vorkommt. Dateien über 10 MB, gescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus E-Mails der letzten 30 Tage gelesen. Diese Postfächer geben nicht an, wann ältere E-Mails gelöscht werden.
- Dateien aus neuen E-Mails werden im Hintergrund nach und nach eingelesen. Nach der ersten Prüfung sind ältere E-Mails dran. Der Vorgang wird wie beim [Verlauf](history.md) pausiert. Keine KI liest die Dateien.

## Was sie senden kann

Eine E-Mail aus einer Aufgabe, aber erst, wenn du sie freigibst. Mit **Ausführen** wird ein Entwurf erstellt. **Prüfen und senden** öffnet ihn, sodass du ihn bearbeiten kannst. Nichts wird gesendet, bevor du **Jetzt senden** auswählst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Wenn du deine eigene App auf deinem eigenen Computer verwendest, ist die Anmeldung nur lesend, bis du selbst den Versand einrichtest.

Unter **Von** kannst du bei der Prüfung eine Adresse auswählen, wenn Gmail diesem Postfach erlaubt, E-Mails über einen deiner Aliasse zu senden. Dazu muss der Alias in den Einstellungen als **Meine** markiert sein: [Deine Adressen](settings.md#your-addresses). Eine Antwort auf eine E-Mail, die an diesen Alias ging, wird von diesem Alias gesendet. Neue E-Mails werden von deiner Postfachadresse gesendet. Direkt vor dem Versand fragt Gmail noch einmal nach. Wenn Gmail die Adresse nicht bestätigt, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die du antwortest. Wenn sie aus einem anderen deiner Postfächer gesendet wird als dem, in dem die E-Mail eingegangen ist, weist dich die Aufgabe vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread der ursprünglichen E-Mail.

Nach dem Versand einer Antwort wird der Thread für ein paar Tage (3, sofern in der Aufgabe nichts anderes steht) mit der Kennzeichnung „Zurückgestellt“ aus deinem Posteingang genommen. Danach wird er wieder angezeigt oder früher, wenn jemand antwortet. Er bleibt nie über den Fälligkeitstermin der Aufgabe hinaus ausgeblendet: Am Arbeitstag davor ist er wieder da. Wenn die Aufgabe heute fällig ist, bleibt er in deinem Posteingang. Bei der Prüfung wirst du vor dem Senden darauf hingewiesen. Das gilt für dein Postfach: Wenn eine Antwort nur die Arbeit zusagt, bleibt die Aufgabe offen.

Du kannst von hier aus einmal auf eine direkte E-Mail reagieren, die von einer persönlichen Gmail-Adresse an dich gesendet wurde, sofern deine Verbindung E-Mails senden kann. Gmail stellt deine Reaktion als Antwort zu. Nach der Zustellung kann sie nicht zurückgenommen werden. Für Gruppen-E-Mails, Blindkopien und geschützte E-Mails gibt es keine Auswahlmöglichkeit.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Wähle unter **E-Mail und Kalender** **Google verbinden** aus und melde dich an. Auf der Google-Seite wird Salesflare als Hersteller von The Machine genannt.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Wenn du dich mit Google registriert und auf dieser Seite Gmail und Kalender freigegeben hast, werden sie automatisch verbunden. E-Mails werden nur mit deiner Freigabe gesendet.

Oder im Dashboard: **Verbindungen**, **E-Mail**, Gmail auswählen und **Mit Google anmelden** auswählen. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Wähle **Mit Google anmelden** aus und melde dich im geöffneten Tab an. Gmail und Google Kalender werden gemeinsam verbunden.

Durch das Koppeln wird die Machine mit deinem Konto verknüpft. Für Gmail ist weiterhin eine eigene Google-Anmeldung erforderlich. Wenn bei einer Gmail-Verbindung **Noch nicht eingerichtet** steht, wähle dort **Gmail verbinden** aus, um den Zugriff zu erlauben. Bis dahin wartet sie und zählt nicht als fehlgeschlagene Synchronisierung.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Wähle **Google öffnen**, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Kalender für dieselbe Adresse wird ebenfalls verbunden.

Möglicherweise muss ein Google-Workspace-Administrator die App zuerst in der Admin-Konsole freigeben.

## Entfernen

- Auf einer gehosteten Machine: Wähle neben der Adresse auf deiner Einrichtungsseite **Trennen** aus. Dadurch werden Gmail und Kalender für diese Adresse getrennt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Anmeldungen. Im Dashboard führt **Trennen ↗** unter „Verbindungen“ dorthin. Mit **Neu verbinden** kannst du dich dort erneut anmelden, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle Gmail und dann **Details** und **Trennen** aus. Die E-Mails werden dann nicht mehr gelesen. Bereits importierte Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung nutzt, wird sie vergessen. Deine anderen Machines behalten ihre Anmeldungen.

## In Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“, dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“, und entferne Salesflare („Mit Google anmelden“ oder gehostet) oder deine eigene App.
