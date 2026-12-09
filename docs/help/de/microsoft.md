---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-E-Mails und -Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe versendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: b22dcb908b65ee63
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails. Beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails.
- **Outlook-Kalender**: deine Termine, nur lesend.

Neue E-Mails kommen normalerweise innerhalb einer Minute an: Microsoft informiert den Hostingdienst, dass dein Posteingang neue E-Mails enthält, ohne die E-Mails selbst mitzuschicken. Der Hostingdienst weist dann deine Machine an, nachzusehen. Ist das nicht eingerichtet, prüft deine Machine alle 5 Minuten.

E-Mails im Ordner „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn etwas davon wichtig ist, wird die E-Mail vollständig gelesen und kann zu einer Aufgabe werden.

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nachdem du sie freigegeben hast. Sie wird über die Adresse des Postfachs selbst versendet, nicht über einen Alias.
- Eine Antwort erscheint in der Outlook-Konversation der E-Mail, auf die sie antwortet.
- Nach dem Versand einer Antwort werden die Nachrichten des Threads für einige Tage in einen Ordner „Zurückgestellt“ in Outlook verschoben (3 Tage, sofern in der Aufgabe nichts anderes angegeben ist). Danach kommen sie zurück in den Posteingang oder früher, wenn jemand antwortet. Sie bleiben nie länger als bis zum Fälligkeitstermin der Aufgabe dort. In der Prüfung wird darauf hingewiesen, bevor du die E-Mail sendest.

Der Kalender wird nie geändert.

## Fotos von Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte zu lesen. Deine Machine verwendet diese Daten nur für Fotos, Berufsbezeichnungen und Unternehmen von Personen, die bereits in deinem Graph sind, und lädt höchstens 200 Fotos pro Tag. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Möglicherweise muss der Admin deiner Organisation die Fotos der Kollegen freigeben. Wenn nicht, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Bei einem Konto, das schon vorher verbunden wurde, gibt es dafür eine Aufgabe: Drücke **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Ein persönliches Konto (Outlook.com, Hotmail) hat keine Kollegen. Die Aufgabe betrifft dann nur die Fotos deiner Kontakte.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Freigabe verlangt, schick deinem Microsoft 365-Admin den Link (**Link kopieren**). Sobald die Freigabe erteilt ist, kann sich jeder in deiner Organisation verbinden. Wenn du der Admin bist, drücke **Ich bin Admin: Jetzt freigeben**.

Oder im Dashboard: Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer, sobald sie [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. E-Mail und Kalender werden gemeinsam verbunden. Nach der Anmeldung bei Microsoft bist du wieder unter **Verbindungen** in deinem Dashboard.

Für IT-Teams mit einer eigenen Microsoft Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Verbindung trennen

- Auf einer gehosteten Machine: Drücke neben dem Konto auf deiner Einrichtungsseite **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto aus und dann **Details**. Drücke anschließend **Trennen**.

## Bei Microsoft deinstallieren

Microsoft lässt uns die Anmeldung nicht widerrufen. Entferne die App deshalb auch dort:

- Geschäfts-, Schul- oder Unikonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
