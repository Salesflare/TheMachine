---
title: Microsoft Outlook und Outlook-Kalender
area: connections
summary: E-Mails und Termine aus Outlook für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, machine/people/ms_photos.py, onboarding.py, machine/fleet/mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 7967d8017f8861f9
---
## Was sie liest

- **Outlook**: alle deine E-Mails. Beim Verbinden die der letzten 7 Tage, danach alle neuen.
- **Outlook-Kalender**: deine Termine, nur zum Lesen.

Neue E-Mails kommen meist innerhalb einer Minute an: Microsoft teilt dem Hosting-Dienst mit, dass dein Posteingang neue E-Mails enthält, ohne deren Inhalt zu übermitteln. Der Hosting-Dienst weist dann deine Machine an, nachzusehen. Wenn das nicht eingerichtet ist, prüft deine Machine alle 5 Minuten.

E-Mails im Ordner „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn etwas davon wichtig ist, wird die E-Mail vollständig gelesen und kann zu einer Aufgabe werden.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, speichert sie als Wissen, nie als Aufgabe. Weitere Infos findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie senden und ändern kann

- Eine E-Mail zu einer Aufgabe, aber erst nachdem du sie freigegeben hast. Sie wird von der Adresse des Postfachs gesendet, nicht von einem Alias.
- Eine Antwort wird in die Outlook-Unterhaltung der E-Mail eingefügt, auf die sie antwortet.
- Dateien werden mitgeschickt, zusammen bis zu 18 MB. Wenn sich eine Datei nicht anhängen lässt, wird nichts gesendet.
- Sobald Outlook die Antwort bestätigt, werden die Nachrichten des Unterhaltungs-Threads im Posteingang für einige Tage in den Ordner „Zurückgestellt“ verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder sobald jemand antwortet, erscheinen sie wieder. Sie bleiben nie über die Frist hinaus zurückgestellt.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…**, während Outlook prüft. In dieser Zeit lässt sich die Antwort nicht bearbeiten. Wenn Outlook die Antwort nicht bestätigen kann, bleibt der Thread an seinem Platz und der Hinweis bleibt unter **Für dich**. Prüfe Outlook, bevor du erneut sendest. Wenn die Antwort bearbeitet wurde, klicke auf **Als erledigt markieren**.

Der Kalender wird nie geändert.

Eine Gmail-Emoji-Reaktion kann in der zugehörigen E-Mail angezeigt werden. Über die Outlook-Verbindung lassen sich keine Reaktionen auf E-Mails senden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, grundlegende Profile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte zu lesen. Deine Machine verwendet diese Informationen nur für Fotos, Jobtitel und Unternehmen von Personen, die bereits in deinem Graph sind, und für bis zu 200 Fotos pro Tag. Bei Personen ohne Foto wird nach 30 Tagen erneut nachgesehen.

Möglicherweise muss der Admin deiner Organisation die Fotos von Kolleginnen und Kollegen freigeben. Falls nicht, wird Outlook trotzdem verbunden, aber ohne diese Fotos. Für ein Konto, das bereits vorher verbunden wurde, erscheint eine Aufgabe: Klicke auf **Neu verbinden** oder auf **Nicht nötig**, um sie endgültig zu schließen. Bei einem persönlichen Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. Die Aufgabe fragt dort nur nach Fotos von Kontakten.

## Verbinden

Auf einer gehosteten Machine:

1. Öffne deine Einrichtungsseite unter app.themachine.computer/setup.
2. Klicke auf **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Admin-Freigabe verlangt, sende deinem Microsoft-365-Admin den Link (**Link kopieren**). Sobald die Freigabe erfolgt ist, kann sich jede Person in deiner Organisation verbinden. Wenn du der Admin bist, klicke auf **Ich bin der Admin: jetzt freigeben**.

Oder im Dashboard: Öffne **Verbindungen**, wähle **E-Mail**, dann Outlook und klicke auf **Mit Microsoft anmelden**. Der Admin-Link steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer, nachdem sie [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook und klicke auf **Mit Microsoft anmelden**. E-Mail und Kalender werden zusammen verbunden. Nach der Anmeldung bei Microsoft kehrst du in deinem Dashboard zu **Verbindungen** zurück.

Für IT-Teams mit einer eigenen Microsoft-Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Wenn deine Organisation die Verbindung blockiert

**Von deiner Organisation blockiert** unter „Verbindungen“ bedeutet, dass die Microsoft-Regeln deines Unternehmens The Machine den Zugriff verwehren. Erneutes Verbinden hilft nicht. Bitte deinen Admin, den Zugriff freizugeben. Deine Machine versucht es alle 15 Minuten erneut und holt selbstständig auf.

Für den Admin in Microsoft Entra:

1. Öffne die Anmeldeprotokolle der Person und suche unter den nicht interaktiven Anmeldungen nach der App **The Machine**.
2. In der fehlgeschlagenen Anmeldung wird die Richtlinie für bedingten Zugriff genannt, die den Zugriff verhindert hat. Gib die App oder die Person dort frei.
3. Wird keine Richtlinie genannt? Prüfe unter „Unternehmensanwendungen“, ob The Machine aktiviert ist und die Person sie verwenden darf.

The Machine liest deine E-Mails auf ihrem eigenen Computer oder Server, nicht auf deinem Arbeitscomputer. Eine Richtlinie, die ein Firmengerät oder dein Büronetzwerk voraussetzt, verhindert den Zugriff.

## Verbindung entfernen

- Auf einer gehosteten Machine: Klicke auf deiner Einrichtungsseite neben dem Konto auf **Trennen**. **Trennen ↗** unter „Verbindungen“ führt dich dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto, dann **Details** und anschließend **Trennen**.

## Bei Microsoft entfernen

Microsoft erlaubt uns nicht, eine Anmeldung zu widerrufen. Entferne den Zugriff deshalb auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
