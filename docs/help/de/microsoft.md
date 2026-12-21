---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-E-Mails und -Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: e2801111e1a33fd1
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails. Beim Verbinden die der letzten 7 Tage, danach alle neuen.
- **Outlook-Kalender**: deine Termine, nur lesbar.

Neue E-Mails kommen normalerweise innerhalb einer Minute an: Microsoft informiert den Hostingdienst, dass dein Posteingang neue E-Mails enthält, ohne die E-Mails selbst weiterzugeben. Der Hostingdienst sagt deiner Machine dann, dass sie nachsehen soll. Wenn das nicht eingerichtet ist, prüft deine Machine alle 5 Minuten.

E-Mails unter „Sonstiges“ und Newsletter werden zunächst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

Auch den Text aus PDF-, Word-, Excel- und PowerPoint-Dateien im Anhang speichert sie als Wissen, niemals als Aufgabe. Weitere Infos: [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nachdem du sie freigegeben hast. Sie wird von der Adresse des Postfachs selbst gesendet, nicht von einem Alias.
- Eine Antwort wird in die Outlook-Unterhaltung zu der E-Mail eingefügt, auf die sie antwortet.
- Dateien können mitgesendet werden, insgesamt bis zu 18 MB. Wenn eine Datei nicht angehängt werden kann, wird nichts gesendet.
- Sobald Outlook die Antwort bestätigt, werden die Nachrichten des Threads im Posteingang für ein paar Tage in einen Ordner für zurückgestellte Nachrichten verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder wenn jemand antwortet, kommen sie zurück. Sie bleiben nie über die Frist hinaus dort.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook die Antwort prüft. In dieser Zeit kannst du sie nicht bearbeiten. Kann Outlook die Antwort nicht bestätigen, bleibt der Thread an Ort und Stelle und die Warnung unter **Für dich** bestehen. Prüfe Outlook, bevor du es erneut versuchst. Wenn die Antwort erledigt ist, wähle **Als erledigt markieren**.

Der Kalender wird nie geändert.

Eine Gmail-Reaktion mit Emoji kann in der zugehörigen E-Mail angezeigt werden. Über die Outlook-Verbindung können keine E-Mail-Reaktionen gesendet werden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte auszulesen. Deine Machine verwendet diese Daten nur für Fotos, Jobtitel und Unternehmen von Personen, die bereits in deinem Graph sind, und höchstens für 200 Fotos pro Tag. Profile ohne Foto werden nach 30 Tagen erneut geprüft.

Der Admin deiner Organisation muss die Fotos von Kolleginnen und Kollegen möglicherweise genehmigen. Wenn das nicht geschieht, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Für ein bereits verbundenes Konto gibt es dafür eine Aufgabe: Wähle **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Bei einem persönlichen Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. In der Aufgabe geht es daher nur um Kontaktfotos.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Wähle **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Adminfreigabe verlangt, schicke deinem Microsoft-365-Admin den Link (**Link kopieren**). Sobald die Freigabe erteilt ist, kann sich jede Person in deiner Organisation verbinden. Wenn du der Admin bist, wähle **Ich bin Admin: jetzt genehmigen**.

Oder im Dashboard: Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook und wähle **Mit Microsoft anmelden**. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer, nachdem du ihn [mit deinem Konto gekoppelt hast](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook und wähle **Mit Microsoft anmelden**. E-Mail und Kalender werden gemeinsam verbunden. Nach der Anmeldung bei Microsoft kehrst du zu **Verbindungen** in deinem Dashboard zurück.

Für IT-Teams mit einer eigenen Microsoft-Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Verbindung entfernen

- Auf einer gehosteten Machine: Wähle auf deiner Einrichtungsseite neben dem Konto **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann das Konto und **Details**, und wähle **Trennen**.

## Unter Microsoft deinstallieren

Microsoft bietet uns keine Möglichkeit, eine Anmeldung zu widerrufen. Entferne die Verbindung deshalb auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
