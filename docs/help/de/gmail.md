---
title: Gmail
area: connections
summary: Liest deine E-Mails und entwirft Antworten in deinem Stil. Sendet eine E-Mail erst, wenn du sie freigibst.
covers: connector:gmail
code: onboarding.py, machine/sources/google_api.py, next_actions.py, machine/search/attachment_passages.py
site: Connect Google, Mail and Calendar, Disconnect, Sign in with Google, Use your own app
order: 10
translated: bb09c7c8220a3648
---
## Was gelesen wird

Alle deine E-Mails: die letzten 7 Tage beim Verbinden und danach alle neuen, eingehenden und ausgehenden. Neue E-Mails erreichen deine Machine innerhalb von etwa einer Minute. Auch von dir gesendete E-Mails werden berücksichtigt, damit sie lernt, wie du schreibst und was du versprochen hast.

E-Mails, die du von einem Senden-als-Alias erhältst, zeigen den Alias als Absender. Wenn Gmail eine E-Mail von diesem Alias als gesendet markiert, wird sie als deine angezeigt.

Werbeaktionen, Newsletter sowie E-Mails aus den Kategorien „Updates“ und „Foren“ werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter, viele auf einmal. Wenn eine davon wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden. Keine wird ungesehen übersprungen.

Eine Emoji-Reaktion aus Gmail erscheint als kleines Emoji unter der E-Mail, auf die sie sich bezieht, nicht als eigene E-Mail. Sie braucht nie eine Antwort und wird nie zu einer Aufgabe.

## Dateien in deinen E-Mails

Deine Machine speichert auch den Text aus PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind. Der Text wird in Abschnitten gespeichert, jeweils mit der Angabe, woher er stammt: einer Seite, einer Überschrift, den Zellen eines Tabellenblatts oder einer Folie. Die Arbeit an einer Aufgabe, „Fragen“ und eine verbundene KI mit aktivierten **Nachrichten** erhalten dann den passenden Abschnitt samt Dateinamen und der E-Mail, mit der die Datei kam.

- Eine Datei ist Wissen, niemals selbst eine Aufgabe.
- Sie gehört zu der E-Mail: Sie hat dieselbe Kategorie Arbeit oder Privat (ein privater Thread in einem geschäftlichen Postfach bleibt Privat), dieselben Regeln und wird entfernt, wenn die E-Mail entfernt wird. Bei aktiviertem Nachrichtenschutz ist sie verschlüsselt.
- Dieselbe Datei wird nur einmal gelesen, auch wenn sie in mehreren E-Mails vorkommt. Dateien über 10 MB, gescannte PDFs und andere Dateitypen werden nicht gespeichert.
- Bei Outlook und anderen E-Mail-Diensten (IMAP) werden nur Dateien aus E-Mails der letzten 30 Tage gelesen: Diese Postfächer geben nicht an, wann du ältere E-Mails löschst.
- Dateien aus neuen E-Mails werden im Hintergrund nach und nach verarbeitet, danach die aus älteren E-Mails, sobald die erste Prüfung abgeschlossen ist. Der Vorgang wird wie bei [Verlauf](history.md) pausiert. Keine KI liest sie.

## Was gesendet werden kann

Eine E-Mail aus einer Aufgabe, und erst nachdem du sie freigegeben hast. Mit „**Ausführen**“ wird ein Entwurf erstellt. „**Prüfen und senden**“ öffnet ihn zum Bearbeiten. Gesendet wird erst, wenn du auf „**Jetzt senden**“ drückst. Bei „**Mit Google anmelden**“ wird Google auch um die Berechtigung zum Senden gebeten. Wenn du deine eigene App auf deinem eigenen Computer nutzt, ist die Anmeldung zunächst nur lesend. Zum Senden musst du es selbst einrichten.

Unter „**Von**“ findest du bei der Prüfung eine kleine Auswahlliste, wenn Gmail für dieses Postfach das Senden über einen deiner Aliasse erlaubt. In den Einstellungen muss einer davon als „**Meine**“ markiert sein, siehe [Deine Adressen](settings.md#your-addresses). Eine Antwort auf eine E-Mail, die an diesen Alias ging, wird von diesem Alias aus begonnen. Neue E-Mails werden von deiner Postfachadresse aus begonnen. Unmittelbar vor dem Senden wird Gmail noch einmal gefragt: Bestätigt Gmail die Adresse nicht, wird nichts gesendet.

Eine Antwort erscheint im Thread der E-Mail, auf die sie antwortet. Wenn sie von einem anderen deiner Postfächer gesendet wird als dem, an das die E-Mail ging, weist die Aufgabe dich vor dem Senden darauf hin. Die Antwort landet trotzdem im Thread der ursprünglichen E-Mail.

Nach dem Senden einer Antwort verschwindet der Thread für einige Tage aus deinem Posteingang und erhält das Label „Zurückgestellt“ (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach kommt er zurück oder früher, wenn jemand antwortet. Er bleibt nie über den Abgabetermin der Aufgabe hinaus verborgen: Am Arbeitstag davor ist er wieder da. Ist die Aufgabe heute fällig, bleibt er im Posteingang. Bei der Prüfung wirst du vor dem Senden darauf hingewiesen. Das gilt für dein Postfach: Eine Antwort, die nur die Arbeit verspricht, lässt die Aufgabe offen.

Reagiere hier einmal auf eine direkte E-Mail von einer einzelnen persönlichen Gmail-Adresse an dich, wenn deine Verbindung das Senden unterstützt. Gmail stellt die Reaktion als Antwort zu und sie kann nach der Zustellung nicht zurückgenommen werden. Für Gruppen-E-Mails, Blindkopien und geschützte E-Mails gibt es keine Auswahlliste.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke unter „**E-Mail und Kalender**“ auf „**Google verbinden**“ und melde dich an. Auf der Google-Seite wird Salesflare als Hersteller von The Machine angezeigt.
3. Gmail und Google Calendar werden gemeinsam verbunden.

Wenn du dich mit Google angemeldet und auf dieser Seite Gmail und Kalender erlaubt hast, werden sie automatisch verbunden. E-Mails werden nur mit deiner Freigabe gesendet.

Oder im Dashboard: Öffne „**Verbindungen**“ und „**E-Mail**“, wähle Gmail und drücke auf „**Mit Google anmelden**“. Danach kehrst du zum Dashboard zurück.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer):

1. Öffne im Dashboard „**Verbindungen**“ und dann „**E-Mail**“, und wähle Gmail.
2. Drücke auf „**Mit Google anmelden**“ und melde dich im geöffneten Tab an. Gmail und Google Calendar werden gemeinsam verbunden.

Durch das Koppeln wird die Machine mit deinem Konto verknüpft. Für Gmail ist weiterhin eine eigene Google-Anmeldung nötig. Wenn bei einer Gmail-Verbindung „**Noch nicht eingerichtet**“ steht, drücke dort auf „**Gmail verbinden**“, um den Zugriff zu erlauben. Bis dahin wartet die Verbindung und wird nicht als fehlgeschlagene Synchronisierung gewertet.

Wenn die Machine nicht gekoppelt ist oder du deinen eigenen Google-OAuth-Client verwendest, öffne dort „**Eigene App nutzen**“ oder führe `assistant connect gmail` aus. Drücke auf „**Google öffnen**“, melde dich an und füge dann die Adresse ein, zu der Google dich weiterleitet. Google Calendar für dieselbe Adresse wird ebenfalls verbunden.

Ein Google-Workspace-Administrator muss die App möglicherweise zuerst in der Admin-Konsole erlauben.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben der Adresse auf „**Trennen**“. Gmail und Calendar für diese Adresse werden entfernt und deine Machine vergisst die Anmeldung. Deine anderen Machines behalten ihre Verbindungen. Im Dashboard führt dich „**Trennen ↗**“ unter „**Verbindungen**“ dorthin. Über „**Neu verbinden**“ meldest du dich dort erneut an, ohne das Dashboard zu verlassen.
- Auf deinem eigenen Computer: Öffne „**Verbindungen**“, wähle Gmail und dann „**Details**“ und „**Trennen**“. Damit wird das Lesen beendet. Bereits importierte Inhalte bleiben erhalten. Sobald keine andere Verbindung mehr diese Google-Anmeldung verwendet, wird sie vergessen. Deine anderen Machines behalten ihre Verbindungen.

## Bei Google deinstallieren

Öffne in deinem Google-Konto „Sicherheit“ und dann „Deine Verbindungen zu Drittanbieter-Apps und -Diensten“. Entferne dort Salesflare (bei „Mit Google anmelden“ oder einer gehosteten Machine) oder deine eigene App.
