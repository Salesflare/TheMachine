---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-E-Mails und Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Bestätigung versendet.
covers: connector:outlook, connector:outlook_calendar
code: machine/sources/ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b300978d022b8565
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails der letzten 7 Tage, wenn du das Konto verbindest, und danach alle neuen E-Mails.
- **Outlook-Kalender**: deine Termine, nur lesbar.

Neue E-Mails treffen normalerweise innerhalb einer Minute ein: Microsoft informiert den Hostingdienst, dass neue E-Mails in deinem Posteingang liegen, ohne deren Inhalt zu übermitteln. Der Hostingdienst weist deine Machine dann an, nachzusehen. Ist das nicht eingerichtet, prüft deine Machine alle 5 Minuten.

E-Mails unter „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, nie als Aufgabe. Weitere Informationen findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nachdem du sie bestätigt hast. Sie wird von der Adresse des Postfachs gesendet, nicht von einem Alias.
- Eine Antwort wird in die Outlook-Konversation der E-Mail eingefügt, auf die sie antwortet.
- Dateien werden mitgesendet, insgesamt bis zu 18 MB. Wenn eine Datei nicht angehängt werden kann, wird nichts gesendet.
- Sobald Outlook die Antwort bestätigt hat, werden die Nachrichten des Threads im Posteingang für einige Tage in den Ordner „Zurückgestellt“ verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder wenn jemand antwortet, werden sie zurückverschoben. Sie bleiben nie über die Frist hinaus dort.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook prüft. In dieser Zeit kannst du die Antwort nicht bearbeiten. Kann Outlook die Antwort nicht bestätigen, bleibt der Thread an seinem Platz und der Hinweis unter **Für dich** bestehen. Prüfe Outlook, bevor du erneut sendest. Wenn die Antwort bearbeitet wurde, wähle „**Als erledigt markieren**“.

Der Kalender wird nie geändert.

Eine Gmail-Emoji-Reaktion kann in der zugehörigen E-Mail angezeigt werden. Über die Outlook-Verbindung lassen sich keine E-Mail-Reaktionen senden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird auch gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte zu lesen. Deine Machine verwendet sie nur für Fotos, Berufsbezeichnungen und Unternehmen von Personen, die bereits in deinem Graph sind, und für höchstens 200 Fotos pro Tag. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Der Admin deiner Organisation muss die Fotos von Kolleginnen und Kollegen möglicherweise genehmigen. Wenn die Genehmigung ausbleibt, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Bei einem Konto, das schon vorher verbunden war, erscheint dafür eine Aufgabe: Wähle „**Neu verbinden**“ oder „**Nicht nötig**“, um sie endgültig zu schließen. Ein persönliches Konto (Outlook.com, Hotmail) hat keine Kolleginnen und Kollegen. Die Aufgabe fragt dort nur nach den Fotos deiner Kontakte.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Wähle „**Microsoft verbinden**“ und melde dich an.
3. Wenn Microsoft eine Admin-Genehmigung anfordert, sende deinem Microsoft 365-Admin den Link über „**Link kopieren**“. Nach der Genehmigung können alle in deiner Organisation die Verbindung herstellen. Wenn du der Admin bist, wähle „**Ich bin Admin: jetzt genehmigen**“.

Oder im Dashboard: Öffne „**Verbindungen**“, dann „**E-Mail**“, wähle Outlook und klicke auf „**Mit Microsoft anmelden**“. Der Admin-Link befindet sich direkt unter der Schaltfläche.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne „**Verbindungen**“, dann „**E-Mail**“, wähle Outlook und klicke auf „**Mit Microsoft anmelden**“. E-Mail und Kalender werden gemeinsam verbunden. Nach der Anmeldung bei Microsoft kehrst du im Dashboard zu „**Verbindungen**“ zurück.

Für IT-Teams mit einer eigenen Microsoft Entra-App: Öffne dort „**Eigene App nutzen**“ oder führe `assistant connect outlook` aus.

## Wenn deine Organisation die Verbindung blockiert

**Von deiner Organisation blockiert** unter „**Verbindungen**“ bedeutet, dass die Microsoft-Regeln deines Unternehmens The Machine blockieren. Eine erneute Verbindung hilft nicht. Bitte deinen Admin, den Zugriff zu erlauben. Deine Machine versucht es alle 15 Minuten erneut und holt die fehlenden Daten selbst nach.

Für den Admin in Microsoft Entra:

1. Öffne die Anmeldeprotokolle der Person und suche unter „Nicht interaktive Anmeldungen“ nach der App **The Machine**.
2. In der fehlgeschlagenen Anmeldung steht, welche Richtlinie für bedingten Zugriff die Verbindung verhindert hat. Erlaube dort den Zugriff für die App oder die Person.
3. Wird keine Richtlinie genannt? Prüfe unter „Unternehmensanwendungen“, ob The Machine aktiviert ist und von der Person verwendet werden darf.

The Machine liest deine E-Mails auf ihrem eigenen Computer oder Server, nicht auf deinem Arbeitscomputer. Eine Richtlinie, die ein Unternehmensgerät oder dein Büronetzwerk verlangt, blockiert die Verbindung.

## Verbindung entfernen

- Auf einer gehosteten Machine: Öffne den Eintrag unter **Verbindungen** und wähle **Details** und dann **Trennen**. Dadurch werden Outlook-E-Mails und der Outlook-Kalender für dieses Konto entfernt.
- Auf deinem eigenen Computer: Öffne „**Verbindungen**“, wähle das Konto und dann „**Details**“ und „**Trennen**“.

## Verbindung in Microsoft entfernen

Microsoft erlaubt uns nicht, eine Anmeldung zu widerrufen. Entferne sie deshalb auch dort:

- Geschäfts-, Schul- oder Unikonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
