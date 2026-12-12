---
title: Microsoft Outlook und Kalender
area: connections
summary: E-Mails und Besprechungen aus Outlook für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 0d97bc7babdbf595
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails, die der letzten 7 Tage beim Verbinden und danach alle neuen.
- **Outlook-Kalender**: deine Besprechungen, nur lesbar.

Neue E-Mails treffen meist innerhalb einer Minute ein: Microsoft informiert den Hostingdienst, dass neue E-Mails in deinem Posteingang liegen, ohne deren Inhalt zu übermitteln. Der Hostingdienst weist dann deine Machine an, nachzusehen. Falls das nicht eingerichtet ist, prüft deine Machine alle 5 Minuten.

E-Mails unter „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn etwas wichtig ist, wird die E-Mail vollständig gelesen und kann zu einer Aufgabe werden.

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nach deiner Freigabe. Sie wird von der Adresse des Postfachs selbst gesendet, nicht von einem Alias.
- Eine Antwort erscheint im Outlook-Unterhaltungsverlauf der E-Mail, auf die sie antwortet.
- Sobald Outlook die Antwort bestätigt, werden die Nachrichten des Threads im Posteingang für einige Tage in einen Ordner „Zurückgestellt“ verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach kommen sie zurück oder wenn jemand antwortet. Sie bleiben nie über die Frist hinaus dort.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook die Antwort prüft. In dieser Zeit kann sie nicht bearbeitet werden. Kann Outlook die Antwort nicht bestätigen, bleibt der Thread an Ort und Stelle und der Warnhinweis unter **Für dich** bestehen. Prüfe Outlook, bevor du die Antwort erneut sendest. Wenn die Antwort bearbeitet wurde, drücke **Als erledigt markieren**.

Der Kalender wird nie geändert.

Eine Emoji-Reaktion aus Gmail kann bei der E-Mail angezeigt werden. Über die Outlook-Verbindung lassen sich keine E-Mail-Reaktionen senden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte auszulesen. Deine Machine verwendet diese Daten nur für Fotos, Jobtitel und Unternehmen von Personen, die bereits in deinem Graph sind, und für höchstens 200 Fotos pro Tag. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Der Admin deiner Organisation muss den Zugriff auf die Fotos von Kolleginnen und Kollegen möglicherweise genehmigen. Wenn nicht, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Für ein Konto, das bereits vorher verbunden wurde, gibt es eine Aufgabe: Drücke **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Ein privates Konto (Outlook.com, Hotmail) hat keine Kolleginnen und Kollegen. Die Aufgabe bezieht sich dort also nur auf die Fotos deiner Kontakte.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Genehmigung anfordert, schicke deinem Microsoft 365-Admin den Link (**Link kopieren**). Sobald die Genehmigung erteilt wurde, kann sich jede Person in deiner Organisation verbinden. Wenn du Admin bist, drücke **Ich bin Admin: jetzt genehmigen**.

Oder im Dashboard: **Verbindungen**, **E-Mail**, Outlook auswählen und **Mit Microsoft anmelden** drücken. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. E-Mail und Kalender werden zusammen verbunden. Nach der Anmeldung bei Microsoft kehrst du im Dashboard zu **Verbindungen** zurück.

Für IT-Teams mit einer eigenen Microsoft Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben dem Konto **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto aus und dann **Details** und **Trennen**.

## Bei Microsoft entfernen

Microsoft lässt uns eine Anmeldung nicht widerrufen. Entferne die Verbindung deshalb auch dort:

- Geschäfts-, Schul- oder Unikonto: myapps.microsoft.com
- Privates Konto: account.live.com/consent/Manage
