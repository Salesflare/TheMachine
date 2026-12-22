---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, etwa iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## Was sie liest

Deinen Posteingang und deinen Ordner „Gesendet“: beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb von Sekunden, wenn dein Anbieter das unterstützt (die meisten tun es), sonst innerhalb von 5 Minuten. Auch von dir gesendete E-Mails zählen mit. So lernt sie, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts geändert, außer dass eine Kopie der E-Mails, die The Machine sendet, in deinem Ordner „Gesendet“ liegt. E-Mails werden nicht als gelesen markiert.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, niemals als Aufgabe. Siehe [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie kann

Sie sendet E-Mails nur mit deiner Zustimmung über den Mailserver deines Anbieters (SMTP) und mit demselben Passwort. Eine Kopie landet in deinem Ordner „Gesendet“. Antworten bleiben im selben Thread. Als Signatur verwendet sie die aus den **Einstellungen**, falls vorhanden, sonst die Signatur am Ende deiner gesendeten E-Mails.

Eine Gmail-Reaktion mit Emoji kann in der E-Mail erscheinen. Über IMAP können keine E-Mail-Reaktionen gesendet werden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Drücke **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle es in den Kontoeinstellungen deines Anbieters:

- iCloud: ein anwendungsspezifisches Passwort auf account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: dein normales Telenet-Mailpasswort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort in deinem Zoho-Konto unter Security.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das Passwort, das Bridge anzeigt. Das funktioniert nur, wenn The Machine auf demselben Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Bei den meisten Anbietern werden die Servereinstellungen automatisch ausgefüllt. Ist deiner nicht dabei? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps bereitstellt: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitsmethode (SSL/TLS oder STARTTLS). The Machine verbindet sich nie ohne TLS.

Verwendest du Gmail oder Microsoft-Mail, auch mit deiner eigenen Domain? Wähle stattdessen **Gmail** oder **Outlook**. Dort meldest du dich ohne Passwort an. Auch die Serverangaben, die du unter Servereinstellungen eingibst, gehören dorthin: Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Hast du eine Adresse von Microsoft 365 eingegeben? Das Formular erkennt sie und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Dadurch wird die Outlook-Anmeldung geöffnet. Wird die Adresse innerhalb weniger Sekunden nicht erkannt, bleibt das Passwortformular verfügbar.

## Wenn es nicht mehr funktioniert

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort zum Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wenn der Server das Passwort weiterhin ablehnt, überprüfe den SMTP-Server unter Servereinstellungen. Bis dahin liest sie nur E-Mails.
- Bei einem fehlgeschlagenen Versand wird eine Adresse genannt: Dein Mailserver hat sie abgelehnt, deshalb wurde an niemanden etwas gesendet. Korrigiere oder entferne die Adresse und sende die E-Mail erneut.
- **Der Mailserver nimmt sie gerade nicht an**: The Machine hat es eine Stunde lang versucht, aber nichts gesendet. Tippe später auf **Erneut senden**.
- **Der Mailserver war nicht erreichbar**: The Machine versucht es automatisch erneut. Wenn es weiterhin nicht klappt, überprüfe den Servernamen unter Servereinstellungen.
- **Das Zertifikat des Mailservers ist für** einen anderen Namen ausgestellt: Bei gemeinsam genutztem Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den angezeigten Namen unter Servereinstellungen ein. The Machine überspringt die Zertifikatsprüfung nie.

## Verbindung entfernen

Öffne **Verbindungen**, wähle das Konto und dann **Details** und **Trennen**. The Machine liest dann keine E-Mails mehr. Alles, was sie bereits übernommen hat, bleibt erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
