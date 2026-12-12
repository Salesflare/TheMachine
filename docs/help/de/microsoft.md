---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-Mails und -Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 8db2a21219893604
---
## Was gelesen wird

- **Outlook**: alle deine Mails der letzten 7 Tage, wenn du die Verbindung herstellst, und danach alle neuen Mails.
- **Outlook-Kalender**: deine Termine, nur lesend.

Neue Mails kommen normalerweise innerhalb einer Minute an: Microsoft informiert den Hostingdienst, dass neue Mails in deinem Posteingang liegen, ohne die Mails selbst zu übermitteln. Der Hostingdienst weist deine Machine dann an, nachzusehen. Wenn das nicht eingerichtet ist, prüft deine Machine alle 5 Minuten.

Mails unter „Sonstiges“ und Newsletter werden zunächst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nachdem du sie freigegeben hast. Sie wird von der Adresse des Postfachs aus gesendet, nicht von einem Alias.
- Eine Antwort wird in die Outlook-Unterhaltung der E-Mail eingefügt, auf die sie antwortet.
- Nachdem eine Antwort gesendet wurde, werden die Nachrichten des Threads für einige Tage in einen Ordner für zurückgestellte Mails in Outlook verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach kommen sie zurück in den Posteingang oder früher, wenn jemand antwortet. Sie bleiben nie länger als bis zum Fälligkeitsdatum der Aufgabe dort. Bei der Prüfung wird dir das vor dem Senden mitgeteilt.

Der Kalender wird nie geändert.

Eine Gmail-Emoji-Reaktion kann in der zugehörigen E-Mail angezeigt werden. Über die Outlook-Verbindung können keine E-Mail-Reaktionen gesendet werden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte auszulesen. Deine Machine verwendet sie nur für Fotos, Jobtitel und Unternehmen von Personen, die bereits in deinem Graph sind. Pro Tag werden höchstens 200 Fotos abgerufen. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Möglicherweise muss die Admin-Person deiner Organisation die Fotos von Kolleginnen und Kollegen freigeben. Wenn nicht, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Für ein Konto, das schon vorher verbunden wurde, gibt es eine Aufgabe: Drück **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Bei einem privaten Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. Deshalb fragt die Aufgabe nur nach Fotos von Kontakten.

## Verbindung herstellen

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drück **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Freigabe verlangt, schick den Link (**Link kopieren**) an die Admin-Person für Microsoft 365. Sobald die Freigabe erteilt ist, können alle in deiner Organisation die Verbindung herstellen. Wenn du selbst Admin bist, drück **Ich bin Admin: jetzt freigeben**.

Oder im Dashboard: Öffne **Verbindungen**, **E-Mail**, wähle Outlook aus und drück **Mit Microsoft anmelden**. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer: Sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer), öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drück **Mit Microsoft anmelden**. Mail und Kalender werden zusammen verbunden. Nach der Anmeldung bei Microsoft kehrst du in deinem Dashboard zu **Verbindungen** zurück.

Für IT-Teams mit einer eigenen Microsoft Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drück **Trennen** neben dem Konto auf deiner Einrichtungsseite. Über **Trennen ↗** unter Verbindungen gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto aus, dann **Details** und anschließend **Trennen**.

## In Microsoft deinstallieren

Microsoft lässt uns die Anmeldung nicht widerrufen. Entferne die Verbindung deshalb auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Privates Konto: account.live.com/consent/Manage
