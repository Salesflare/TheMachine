---
title: Microsoft Outlook und Kalender
area: connections
summary: Outlook-E-Mails und -Termine für Microsoft 365 und Outlook.com. E-Mails werden erst nach deiner Freigabe gesendet.
covers: connector:outlook, connector:outlook_calendar
code: ms_graph.py, ms_photos.py, onboarding.py, mail_wake.py
site: Connect Microsoft, Copy link, I'm the admin: approve now, Disconnect, Sign in with Microsoft, Use your own app
order: 12
translated: 4c7e37514a2e0251
---
## Was gelesen wird

- **Outlook**: alle deine E-Mails der letzten 7 Tage, wenn du die Verbindung herstellst, und danach alle neuen E-Mails.
- **Outlook-Kalender**: deine Termine, nur zum Lesen.

Neue E-Mails kommen normalerweise innerhalb einer Minute an: Microsoft informiert den Hosting-Dienst, dass neue E-Mails in deinem Posteingang sind, ohne deren Inhalt mitzuschicken. Der Hosting-Dienst weist dann deine Machine an, nachzusehen. Ist das nicht eingerichtet, prüft deine Machine den Posteingang alle 5 Minuten.

E-Mails unter „Sonstiges“ und Newsletter werden zuerst kurz geprüft: Absender, Betreff und ein paar Wörter. Wenn eine E-Mail wichtig ist, wird sie vollständig gelesen und kann zu einer Aufgabe werden.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, aber niemals als Aufgabe. Weitere Infos findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was gesendet und geändert werden kann

- Eine E-Mail aus einer Aufgabe, aber nur, nachdem du sie freigegeben hast. Sie wird von der Adresse des Postfachs selbst gesendet, nicht von einem Alias.
- Eine Antwort wird in der Outlook-Unterhaltung der E-Mail gesendet, auf die sie antwortet.
- Dateien werden mitgeschickt, insgesamt bis zu 18 MB. Wenn eine Datei nicht angehängt werden kann, wird nichts gesendet.
- Sobald Outlook die Antwort bestätigt, werden die Nachrichten des Threads im Posteingang für ein paar Tage in einen Ordner für zurückgestellte E-Mails verschoben (3 Tage, sofern in der Aufgabe nichts anderes steht). Danach oder sobald jemand antwortet, kommen sie zurück. Sie bleiben nie über die Frist hinaus dort.
- Die Aufgabe bleibt unter **Für dich** und zeigt **Wird gesendet…** an, während Outlook die Antwort prüft. In dieser Zeit kannst du die Antwort nicht bearbeiten. Kann Outlook sie nicht bestätigen, bleibt der Thread an Ort und Stelle und die Warnung weiterhin unter **Für dich**. Prüfe Outlook, bevor du die Antwort erneut sendest. Wenn die Antwort erledigt ist, drücke **Erledigt**.

Der Kalender wird nie geändert.

Eine Gmail-Emoji-Reaktion kann in der E-Mail angezeigt werden. Über die Outlook-Verbindung können keine E-Mail-Reaktionen gesendet werden.

## Fotos von Kolleginnen, Kollegen und Kontakten

Microsoft wird außerdem gebeten, die Basisprofile in deiner Organisation (Name, E-Mail-Adresse und Foto) sowie deine Outlook-Kontakte auszulesen. Deine Machine verwendet diese Informationen nur für Fotos, Berufsbezeichnungen und Unternehmen von Personen, die bereits in deinem Graph sind, und zwar für bis zu 200 Fotos pro Tag. Profile ohne Foto werden nach 30 Tagen erneut geprüft.

Möglicherweise muss der Admin deiner Organisation die Fotos von Kolleginnen und Kollegen freigeben. Wenn nicht, wird Outlook trotzdem verbunden, nur ohne diese Fotos. Bei einem Konto, das schon vorher verbunden war, gibt es dazu eine Aufgabe: Drücke **Neu verbinden** oder **Nicht nötig**, um sie dauerhaft zu schließen. Bei einem persönlichen Konto (Outlook.com, Hotmail) gibt es keine Kolleginnen und Kollegen. Die Aufgabe fragt daher nur nach Fotos von Kontakten.

## Verbindung herstellen

Bei einer gehosteten Machine:

1. Öffne deine Setup-Seite unter app.themachine.computer/setup.
2. Drücke **Microsoft verbinden** und melde dich an.
3. Wenn Microsoft eine Adminfreigabe verlangt, schicke deinem Microsoft 365-Admin den Link (**Link kopieren**). Nach der Freigabe kann sich jede Person in deiner Organisation verbinden. Wenn du selbst Admin bist, drücke **Ich bin Admin: jetzt freigeben**.

Oder öffne im Dashboard **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. Der Link für den Admin steht direkt unter der Schaltfläche.

Auf deinem eigenen Computer, sobald er [mit deinem Konto gekoppelt ist](friends.md#a-machine-on-your-own-computer): Öffne **Verbindungen**, dann **E-Mail**, wähle Outlook aus und drücke **Mit Microsoft anmelden**. E-Mail und Kalender werden zusammen verbunden. Nach der Anmeldung bei Microsoft kehrst du in deinem Dashboard zu **Verbindungen** zurück.

Für IT-Teams mit eigener Microsoft Entra-App: Öffne dort **Eigene App nutzen** oder führe `assistant connect outlook` aus.

## Wenn deine Organisation die Verbindung blockiert

**Von deiner Organisation blockiert** unter „Verbindungen“ bedeutet, dass die Microsoft-Regeln deines Unternehmens The Machine blockieren. Eine erneute Verbindung hilft nicht. Bitte deinen Admin, den Zugriff zu erlauben. Deine Machine versucht es alle 15 Minuten erneut und holt die fehlenden Daten automatisch nach.

Für den Admin in Microsoft Entra:

1. Öffne die Anmeldeprotokolle der Person und suche unter den nicht interaktiven Anmeldungen nach der App **The Machine**.
2. In der fehlgeschlagenen Anmeldung steht, welche Richtlinie für bedingten Zugriff den Zugriff verhindert hat. Erlaube dort die App oder die Person.
3. Wird keine Richtlinie genannt? Prüfe unter „Unternehmensanwendungen“, ob The Machine aktiviert ist und von der Person verwendet werden darf.

The Machine liest deine E-Mails auf ihrem eigenen Computer oder Server, nicht auf deinem Arbeitscomputer. Eine Richtlinie, die ein Unternehmensgerät oder das Büronetzwerk voraussetzt, blockiert sie.

## Verbindung trennen

- Bei einer gehosteten Machine: Drücke auf deiner Setup-Seite neben dem Konto **Trennen**. Über **Trennen ↗** unter „Verbindungen“ gelangst du dorthin.
- Auf deinem eigenen Computer: Öffne **Verbindungen**, wähle das Konto aus und dann **Details** und **Trennen**.

## Bei Microsoft entfernen

Microsoft erlaubt uns nicht, eine Anmeldung zu widerrufen. Entferne sie daher auch dort:

- Geschäfts- oder Schulkonto: myapps.microsoft.com
- Persönliches Konto: account.live.com/consent/Manage
