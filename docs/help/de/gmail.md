---
title: Gmail
area: connections
summary: Liest deine E-Mails und entwirft Antworten in deinem Stil. E-Mails werden erst gesendet, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: c7d1546a0af4a304
---
## Was gelesen wird

Alle deine E-Mails: die letzten 7 Tage beim Verbinden und danach alle neuen, ein- und ausgehenden. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch gesendete E-Mails zählen, damit sie lernt, wie du schreibst und was du versprochen hast.

E-Mails, die du über einen Sendealias empfängst, zeigen den Alias als Absender. Wenn Gmail E-Mails von diesem Alias als gesendet markiert, werden sie als deine angezeigt.

Werbe-E-Mails, Newsletter sowie E-Mails aus den Kategorien „Updates“ und „Foren“ werden zuerst kurz angesehen: Absender, Betreff und ein paar Wörter, bei vielen gleichzeitig. Wenn eine davon wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine E-Mail bleibt ungesehen.

Eine Emoji-Reaktion aus Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, nicht als eigene E-Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Dateien in deinen E-Mails

Deine Machine speichert auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind. Der Text wird in Abschnitte aufgeteilt, jeweils mit Angabe, woher er stammt: eine Seite, eine Überschrift, die Zellen eines Tabellenblatts oder eine Folie. Die Arbeit an einer Aufgabe, „Fragen“ und eine verbundene KI mit aktivierten **Nachrichten** erhalten dann den passenden Abschnitt zusammen mit dem Dateinamen und der E-Mail, an die die Datei angehängt war.

- Eine Datei ist Wissen, niemals selbst eine Aufgabe.
- Sie gehört zu ihrer E-Mail: derselbe Bereich „Arbeit“ oder „Privat“ (ein privater E-Mail-Thread in einem geschäftlichen Postfach bleibt „Privat“), dieselben Regeln, und sie wird gelöscht, wenn die E-Mail gelöscht wird. Bei aktiviertem Nachrichtenschutz wird sie verschlüsselt.
- Dieselbe Datei in mehreren E-Mails wird nur einmal gelesen. Dateien über 10 MB, gescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus E-Mails der letzten 30 Tage gelesen: Diese Postfächer geben nicht an, wann du ältere E-Mails löschst.
- Dateien aus neuen E-Mails werden im Hintergrund nach und nach verarbeitet, danach die aus älteren E-Mails, sobald der erste Durchlauf abgeschlossen ist. Der Vorgang wird wie bei [Verlauf](history.md) pausiert. Keine KI liest sie.

## Was gesendet werden kann

Eine E-Mail zu einer Aufgabe, und erst nachdem du sie freigegeben hast. Mit **Ausführen** wird ein Entwurf erstellt. **Prüfen und senden** öffnet ihn, damit du ihn bearbeiten kannst. Gesendet wird erst, wenn du auf **Jetzt senden** drückst. **Mit Google anmelden** bittet Google auch um die Berechtigung zum Senden. Mit deiner eigenen App auf deinem eigenen Computer ist die Anmeldung zunächst nur lesend. Das Senden musst du selbst hinzufügen.

**Von** in der Prüfung ist eine kleine Auswahlliste, wenn Gmail diesem Postfach erlaubt, E-Mails über einen deiner Aliasse zu senden, also über einen Alias, der in den **Einstellungen** unter [Deine Adressen](settings.md#your-addresses) als **Meine** markiert ist. Eine Antwort auf eine E-Mail, die über diesen Alias eingegangen ist, wird von diesem Alias aus gesendet. Neue E-Mails werden von deiner Postfachadresse aus gesendet. Direkt vor dem Senden wird Gmail erneut gefragt: Wenn Gmail die Adresse nicht bestätigt, wird nichts gesendet.

Eine Antwort wird in den Thread der E-Mail eingefügt, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die E-Mail eingegangen ist, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread des Empfängers.

Nachdem eine Antwort gesendet wurde, wird ihr Thread für einige Tage aus deinem Posteingang entfernt und mit dem Label „Zurückgestellt“ versehen (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach erscheint er wieder, oder früher, wenn jemand antwortet. Er bleibt nie über die Frist der Aufgabe hinaus verborgen: Am Arbeitstag davor erscheint er wieder. Ist die Aufgabe heute fällig, bleibt der Thread im Posteingang. Bei der Prüfung wirst du vor dem Senden darauf hingewiesen. Das betrifft nur dein Postfach: Eine Aufgabe bleibt offen, wenn eine Antwort lediglich die Arbeit verspricht.

Du kannst von hier aus einmal auf eine direkte E-Mail von einer persönlichen Gmail-Adresse an dich reagieren, wenn deine Verbindung E-Mails senden kann. Gmail stellt die Reaktion als Antwort zu. Nach der Zustellung kann sie nicht zurückgenommen werden. Für Gruppen-E-Mails, Blindkopien und geschützte E-Mails gibt es keine Auswahlliste.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter **E-Mail und Kalender** auf **Google verbinden** und melde dich an. Auf der Google-Seite wird Salesflare genannt, das The Machine entwickelt.
3. Gmail und Google Kalender werden gemeinsam verbunden.

Hast du dich mit Google registriert und auf diesem Bildschirm den Zugriff auf Gmail und Google Kalender erlaubt? Dann werden sie automatisch verbunden. E-Mails werden nur mit deiner Zustimmung gesendet.

Oder öffne im Dashboard **Verbindungen**, dann **E-Mail**, wähle Gmail aus und drücke auf **Mit Google anmelden**. Danach kommst du zurück zum Dashboard.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto verknüpft hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle Gmail aus.
2. Drücke auf **Mit Google anmelden** und melde dich im neuen Tab an. Gmail und Google Kalender werden gemeinsam verbunden.

Durch die Verknüpfung wird die Machine mit deinem Konto verbunden. Für Gmail ist weiterhin eine eigene Google-Anmeldung nötig. Wenn bei einer Gmail-Verbindung **Noch nicht eingerichtet** steht, drücke dort auf **Gmail verbinden**, um den Zugriff zu erlauben. Bis dahin wartet die Verbindung und zählt nicht als fehlgeschlagene Synchronisierung.

Möchtest du lieber keine Verbindung herstellen? Verwende deinen eigenen Google-OAuth-Client: Öffne dort **Eigene App nutzen** oder führe `assistant connect gmail` aus. Drücke auf **Google öffnen** und melde dich an. Google Kalender wird für dieselbe Adresse ebenfalls verbunden.

In der App von The Machine, auf deinem Handy oder Computer und in einem Browser auf dem Computer der Machine geht es von selbst weiter, sobald du den Zugriff erlaubt hast.

Drücke in einem anderen Browser auf **In der App von The Machine öffnen**: Die Einrichtung wird dort fortgesetzt und die Seite, die du verlassen hast, aktualisiert sich automatisch. Keine App auf diesem Gerät? Drücke auf **App herunterladen** oder auf **Stattdessen eine Adresse einfügen**: Erlaube den Zugriff, kopiere dann die Adresse der Seite, die sich nicht öffnet, und füge sie im Dashboard ein.

Googles Seite geschlossen oder erst spät zurückgekommen? Die Einrichtung ist noch geöffnet: Drücke auf **Google noch einmal öffnen**.

Ein Google-Workspace-Administrator muss der App möglicherweise zuerst in der Admin-Konsole Zugriff gewähren.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf **Trennen**. Dadurch werden Gmail und Google Kalender für diese Adresse getrennt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Verbindung. Im Dashboard führt dich **Trennen ↗** unter **Verbindungen** dorthin. Mit **Neu verbinden** meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann Gmail und **Details**, und drücke auf **Trennen**. Die E-Mails werden dann nicht mehr gelesen. Bereits abgerufene Inhalte bleiben erhalten. Wenn keine andere Verbindung diese Google-Anmeldung nutzt, wird sie vergessen. Deine anderen Machines behalten ihre Verbindung.

## Bei Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (bei „Mit Google anmelden“ oder einer gehosteten Machine) oder deine eigene App.
