---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, etwa iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## Was gelesen wird

Dein Posteingang und dein Gesendet-Ordner: beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails. Neue E-Mails kommen innerhalb weniger Sekunden auf deiner Machine an, wenn dein Anbieter das unterstützt (die meisten tun es), andernfalls innerhalb von 5 Minuten. Auch von dir gesendete E-Mails zählen. So lernt sie, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts geändert, außer dass eine Kopie der von The Machine gesendeten E-Mails in deinem Gesendet-Ordner abgelegt wird. E-Mails werden nicht als gelesen markiert.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, behält sie als Wissen, niemals als Aufgabe. Siehe [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie kann

Sie sendet E-Mails nur mit deiner Zustimmung über den Mailserver deines Anbieters (SMTP) und mit demselben Passwort. Eine Kopie wird in deinem Gesendet-Ordner abgelegt. Antworten bleiben im selben E-Mail-Verlauf. Als Signatur verwendet sie die aus den **Einstellungen**, andernfalls die Signatur am Ende deiner gesendeten E-Mails.

Eine Gmail-Emoji-Reaktion kann in der E-Mail angezeigt werden. Mit IMAP lassen sich keine E-Mail-Reaktionen senden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Klicke auf **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle eins in deinen Kontoeinstellungen beim Anbieter:

- iCloud: ein anwendungsspezifisches Passwort auf account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: dein normales Telenet-Mail-Passwort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort unter Security in deinem Zoho-Konto.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das von Bridge angezeigte Passwort. Das funktioniert nur, wenn The Machine ebenfalls auf diesem Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Für die meisten Anbieter werden die Servereinstellungen automatisch ausgefüllt. Dein Anbieter wird nicht gefunden? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps bereitstellt: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitsmethode (SSL/TLS oder STARTTLS). The Machine verbindet sich nie ohne TLS.

Gmail- oder Microsoft-E-Mails, auch über deine eigene Domain? Wähle stattdessen **Gmail** oder **Outlook**. Die Anmeldung funktioniert dort ohne Passwort. Auch Serverangaben, die du unter „Servereinstellungen“ eingibst, werden dort verwendet: Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Hast du eine Adresse von Microsoft 365 eingegeben? Das Formular erkennt sie und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Damit öffnet sich die Outlook-Anmeldung. Wird die Adresse nicht innerhalb weniger Sekunden erkannt, bleibt das Passwortfeld bestehen.

## Wenn die Verbindung abbricht

- **Der Mailserver hat das Passwort abgelehnt**: Du hast dein Passwort geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort zum Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wenn das Passwort weiterhin abgelehnt wird, prüfe den SMTP-Server unter „Servereinstellungen“. Bis dahin liest sie nur E-Mails.
- Bei einem fehlgeschlagenen Sendeversuch wird eine Adresse angezeigt: Dein Mailserver hat die E-Mail abgelehnt. Sie wurde an niemanden gesendet. Korrigiere oder entferne die Adresse und sende die E-Mail erneut.
- **Der Mailserver nimmt die E-Mail gerade nicht an**: Sie hat es eine Stunde lang versucht, aber nichts wurde gesendet. Tippe später auf **Erneut senden**.
- **Der Mailserver war nicht erreichbar**: Sie versucht es automatisch erneut. Wenn es weiterhin nicht klappt, prüfe den Servernamen unter „Servereinstellungen“.
- **Das Zertifikat des Mailservers gilt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den unter „Servereinstellungen“ angezeigten Namen ein. The Machine überspringt die Zertifikatsprüfung nie.

## Entfernen

Öffne **Verbindungen**, wähle das Konto und dann **Details** und **Trennen**. Sie liest dann keine E-Mails mehr. Was sie bereits übernommen hat, bleibt erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
