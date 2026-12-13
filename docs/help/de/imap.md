---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, zum Beispiel iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## Was sie liest

Deinen Posteingang und den Ordner „Gesendet“: beim Verbinden die letzten 7 Tage und danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb von Sekunden, wenn dein Anbieter das unterstützt (die meisten tun es), andernfalls innerhalb von 5 Minuten. Auch von dir gesendete E-Mails zählen dazu. So lernt sie, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts geändert. Die einzige Ausnahme ist eine Kopie der E-Mails, die The Machine sendet, im Ordner „Gesendet“. E-Mails werden nicht als gelesen markiert.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, nie als Aufgabe. Weitere Informationen findest du unter [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie kann

Sie sendet E-Mails erst, wenn du **Senden** drückst, über den Mailserver deines Anbieters (SMTP) und mit demselben Passwort. Eine Kopie landet im Ordner „Gesendet“. Antworten bleiben im selben E-Mail-Verlauf. Als Signatur verwendet sie die aus den **Einstellungen**, andernfalls die Signatur, mit der deine gesendeten E-Mails enden.

Eine Gmail-Emoji-Reaktion kann in der E-Mail angezeigt werden. Über IMAP lassen sich keine E-Mail-Reaktionen senden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Drücke **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle es in den Kontoeinstellungen deines Anbieters:

- iCloud: ein anwendungsspezifisches Passwort auf account.apple.com.
- Yahoo: Kontosicherheit, App-Passwort generieren.
- Fastmail: Einstellungen, Datenschutz und Sicherheit, App-Passwörter.
- Telenet: dein normales Telenet-Mail-Passwort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort in deinem Zoho-Konto unter Sicherheit.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das dort angezeigte Passwort. Das funktioniert nur, wenn The Machine auf demselben Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Bei den meisten Anbietern werden die Servereinstellungen automatisch ausgefüllt. Wird deiner nicht gefunden? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps nennt: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitseinstellung (SSL/TLS oder STARTTLS). The Machine verbindet sich nie ohne TLS.

Verwendest du Gmail oder Microsoft-Mail, auch mit deiner eigenen Domain? Wähle stattdessen **Gmail** oder **Outlook**. Dort meldest du dich ohne Passwort an. Auch Server, die du unter „Servereinstellungen“ eingibst, gehören zu diesen Optionen: Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Hast du eine Microsoft-365-Adresse eingegeben? Das Formular erkennt sie und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Dadurch öffnet sich die Outlook-Anmeldung. Wird die Adresse nicht innerhalb weniger Sekunden erkannt, bleibt das Passwortformular angezeigt.

## Wenn die Verbindung abbricht

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort zum Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wird das Passwort weiterhin abgelehnt, prüfe den SMTP-Server unter „Servereinstellungen“. Bis dahin liest sie nur E-Mails.
- **Der Mailserver war nicht erreichbar**: Sie versucht es automatisch erneut. Schlägt es weiterhin fehl, prüfe den Servernamen unter „Servereinstellungen“.
- **Das Zertifikat des Mailservers gilt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den unter „Servereinstellungen“ angezeigten Namen ein. The Machine überspringt die Zertifikatsprüfung nie.

## Verbindung trennen

Öffne **Verbindungen**, wähle das Konto und dann **Details** und **Trennen**. Die E-Mails werden nicht mehr gelesen, aber bereits importierte Inhalte bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
