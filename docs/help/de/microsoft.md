---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-E-Mails und -Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 86c8f4ffa737780e
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails, die letzten 7 Tage beim Verbinden und danach alle neuen E-Mails.
- **Outlook-Kalender**: deine Termine, nur zum Lesen.

Neue E-Mails treffen normalerweise innerhalb einer Minute ein: Microsoft informiert den Hosting-Dienst, dass neue E-Mails in deinem Posteingang liegen, ohne deren Inhalt zu übermitteln. Der Hosting-Dienst weist deine Machine dann an, nachzusehen. Ist das nicht eingerichtet, prüft deine Machine alle 5 Minuten.

E-Mails in „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

Der Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, wird ebenfalls als Wissen gespeichert, aber nie als Aufgabe. Weitere Infos findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst, nachdem du sie freigegeben hast. Sie wird von der Adresse des Postfachs gesendet, nicht von einem Alias.
- Eine Antwort wird in den Outlook-Unterhaltungsverlauf der E-Mail eingefügt, auf die sie antwortet.
- Dateien werden mitgesendet, zusammen bis zu 18 MB. Kann eine Datei nicht angehängt werden, wird nichts gesendet.
- Sobald Outlook die Antwort bestätigt hat, werden die Nachrichten des Unterhaltungsverlaufs aus dem Posteingang für ein paar Tage in den Ordner „Zurückgestellt“ verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder sobald jemand antwortet, kommen sie zurück. Sie bleiben nie über die Frist hinaus zurückgestellt.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook die Antwort prüft. In dieser Zeit kannst du sie nicht bearbeiten. Kann Outlook die Antwort nicht bestätigen, bleibt der Unterhaltungsverlauf an seinem Platz und die Warnung bleibt unter **Für dich**. Prüfe Outlook, bevor du die Antwort erneut sendest. Sobald die Antwort bearbeitet wurde, wähle **Als erledigt markieren**.

Der Kalender wird nie geändert.

Eine Emoji-Reaktion aus Gmail kann in der E-Mail angezeigt werden. Über die Outlook-Verbindung lassen sich keine Reaktionen auf E-Mails senden.

## Fotos von Kolleginnen und Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte zu lesen. Deine Machine nutzt sie ausschließlich für Fotos, Jobtitel und Unternehmen von Personen, die bereits in deinem Graph sind. Es werden höchstens 200 Fotos pro Tag abgerufen. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Möglicherweise muss der Admin deiner Organisation die Fotos von Kolleginnen und Kollegen freigeben. Ist das nicht der Fall, wird Outlook trotzdem verbunden, aber ohne diese Fotos. Für ein Konto, das schon vorher verbunden war, erscheint dann eine Aufgabe: Wähle **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Bei einem persönlichen Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. Die Aufgabe fragt daher nur nach Fotos von Kontakten.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Wähle **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Freigabe verlangt, sende deinem Microsoft-365-Admin den Link (**Link kopieren**). Sobald die Freigabe erteilt ist, können sich alle in deiner Organisation verbinden. Wenn du der Admin bist, wähle **Ich bin Admin: jetzt freigeben**.

Oder im Dashboard: Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook und anschließend **Mit Microsoft anmelden**. Den Admin-Link findest du direkt unter der Schaltfläche.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook und anschließend **Mit Microsoft anmelden**. E-Mail und Kalender werden zusammen verbunden. Nach der Anmeldung bei Microsoft kehrst du zu **Verbindungen** in deinem Dashboard zurück.

Für IT-Teams mit einer eigenen Microsoft-Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Wenn deine Organisation die Verbindung blockiert

**Von deiner Organisation blockiert** unter „Verbindungen“ bedeutet, dass die Microsoft-Regeln deines Unternehmens The Machine blockieren. Erneutes Verbinden hilft nicht. Bitte deinen Admin, den Zugriff zu erlauben. Deine Machine versucht es alle 15 Minuten erneut und holt die ausstehenden Daten selbstständig nach.

Für den Admin in Microsoft Entra:

1. Öffne die Anmeldeprotokolle der betreffenden Person und suche unter den nicht interaktiven Anmeldungen nach der App **The Machine**.
2. In der fehlgeschlagenen Anmeldung steht, welche Richtlinie für bedingten Zugriff die Verbindung blockiert hat. Erlaube dort den Zugriff für die App oder die Person.
3. Keine Richtlinie angegeben? Prüfe unter „Unternehmensanwendungen“, ob The Machine aktiviert ist und von der Person verwendet werden darf.

The Machine liest deine E-Mails auf dem eigenen Computer oder Server, nicht auf deinem Arbeitscomputer. Eine Richtlinie, die ein Unternehmensgerät oder dein Büronetzwerk voraussetzt, blockiert die Verbindung.

## Verbindung trennen

- Auf einer gehosteten Machine: Wähle auf deiner Einrichtungsseite neben dem Konto **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto und dann **Details** und anschließend **Trennen**.

## In Microsoft deinstallieren

Microsoft ermöglicht es uns nicht, eine Anmeldung zu widerrufen. Entferne den Zugriff deshalb auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
