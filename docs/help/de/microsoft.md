---
title: Microsoft Outlook und Kalender
area: connections
summary: E-Mails und Termine aus Outlook für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 1681f8a64162c0f7
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails der letzten 7 Tage beim Verbinden, danach alle neuen.
- **Outlook-Kalender**: deine Termine, nur lesend.

Neue E-Mails treffen normalerweise innerhalb einer Minute ein: Microsoft informiert den Hosting-Dienst, dass neue E-Mails in deinem Posteingang liegen, ohne die E-Mails mitzuschicken. Der Hosting-Dienst weist deine Machine dann an, nachzusehen. Ist das nicht eingerichtet, prüft deine Machine alle 5 Minuten.

E-Mails im Ordner „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine davon wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, aber niemals als Aufgabe. Weitere Informationen findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber erst nach deiner Freigabe. Sie wird von der Adresse des Postfachs selbst gesendet, nicht von einem Alias.
- Eine Antwort wird in den Outlook-Unterhaltungsstrang der E-Mail eingefügt, auf die sie antwortet.
- Sobald Outlook die Antwort bestätigt, werden die Nachrichten des Threads im Posteingang für einige Tage in einen Ordner „Zurückgestellt“ verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder sobald jemand antwortet, kommen sie zurück. Spätestens zum Ablauf der Frist sind sie wieder da.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook prüft. In dieser Zeit lässt sich die Antwort nicht bearbeiten. Kann Outlook die Antwort nicht bestätigen, bleibt der Thread an Ort und Stelle und der Hinweis bleibt unter **Für dich**. Prüfe Outlook, bevor du es erneut sendest. Wenn die Antwort bearbeitet wurde, drücke **Als erledigt markieren**.

Der Kalender wird nie geändert.

Eine Gmail-Emoji-Reaktion kann bei der zugehörigen E-Mail angezeigt werden. Über die Outlook-Verbindung lassen sich keine E-Mail-Reaktionen senden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte auszulesen. Deine Machine verwendet diese Daten nur für Fotos, Berufsbezeichnungen und Unternehmen von Personen, die bereits in deinem Graph sind, und zwar für bis zu 200 Fotos pro Tag. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Möglicherweise muss der Admin deiner Organisation die Fotos der Kolleginnen und Kollegen freigeben. Wenn nicht, lässt sich Outlook trotzdem verbinden, nur ohne diese Fotos. Für ein Konto, das schon vorher verbunden war, gibt es eine Aufgabe: Drücke **Neu verbinden** oder **Nicht nötig**, um sie endgültig zu schließen. Bei einem persönlichen Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. Die Aufgabe fragt daher nur nach Fotos von Kontakten.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Drücke **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Freigabe verlangt, schicke deinem Microsoft-365-Admin den Link (**Link kopieren**). Sobald die Freigabe erteilt ist, kann sich jede Person in deiner Organisation verbinden. Wenn du selbst Admin bist, drücke **Ich bin Admin: jetzt freigeben**.

Oder öffne im Dashboard **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer: Sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer), öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. E-Mail und Kalender werden gemeinsam verbunden. Nach der Anmeldung bei Microsoft bist du wieder unter **Verbindungen** in deinem Dashboard.

Für IT-Teams mit einer eigenen Microsoft-Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Verbindung entfernen

- Auf einer gehosteten Machine: Drücke auf deiner Einrichtungsseite neben dem Konto **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, dann das Konto und **Details**, anschließend **Trennen**.

## Bei Microsoft deinstallieren

Microsoft lässt uns die Anmeldung nicht widerrufen. Entferne die Verbindung deshalb auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
