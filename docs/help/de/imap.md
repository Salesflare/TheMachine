---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, zum Beispiel iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## Was gelesen wird

Dein Posteingang und dein Ordner „Gesendet“: die letzten 7 Tage beim Verbinden, danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb von Sekunden, wenn dein Anbieter das unterstützt (die meisten tun es), sonst innerhalb von 5 Minuten. Auch von dir gesendete E-Mails zählen, damit sie lernt, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

Dein Postfach bleibt unverändert. Nur von dem, was The Machine sendet, wird eine Kopie im Ordner „Gesendet“ abgelegt. E-Mails werden nicht als gelesen markiert.

## Was möglich ist

The Machine sendet E-Mails erst, wenn du auf **Senden** drückst. Dafür verwendet sie den Mailserver deines Anbieters (SMTP) und dasselbe Passwort. Eine Kopie landet im Ordner „Gesendet“. Antworten bleiben im selben E-Mail-Verlauf. Als Signatur wird die aus **Einstellungen** verwendet, falls vorhanden. Andernfalls nimmt sie die Signatur, mit der deine gesendeten E-Mails enden.

Bei E-Mails in Gmail kann eine Emoji-Reaktion angezeigt werden. Über IMAP lassen sich keine Reaktionen senden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Drücke **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle eines in den Kontoeinstellungen deines Anbieters:

- iCloud: ein anwendungsspezifisches Passwort unter account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: dein normales Telenet-Mail-Passwort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort unter Security in deinem Zoho-Konto.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das dort angezeigte Passwort. Das funktioniert nur, wenn The Machine auf demselben Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Für die meisten Anbieter werden die Servereinstellungen automatisch ausgefüllt. Wird dein Anbieter nicht gefunden? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps bereitstellt: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitsmethode (SSL/TLS oder STARTTLS). The Machine stellt niemals eine Verbindung ohne TLS her.

Verwendest du Gmail oder Microsoft-Mail, auch mit deiner eigenen Domain? Wähle stattdessen **Gmail** oder **Outlook**. Dort meldest du dich ohne Passwort an. Auch die Servereinstellungen, die du unter „Servereinstellungen“ eingibst, werden dort verwendet: Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Du hast eine Microsoft-365-Adresse eingegeben? Das Formular erkennt sie und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Dadurch wird die Outlook-Anmeldung geöffnet. Wird die Adresse innerhalb weniger Sekunden nicht erkannt, bleibt das Passwortformular verfügbar.

## Wenn die Verbindung abbricht

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort beim Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Falls der Server das Passwort weiterhin ablehnt, überprüfe den SMTP-Server unter **Servereinstellungen**. Bis dahin kann The Machine nur E-Mails lesen.
- **Der Mailserver war nicht erreichbar**: The Machine versucht es automatisch erneut. Falls es weiterhin nicht klappt, überprüfe den Servernamen unter **Servereinstellungen**.
- **Das Zertifikat des Mailservers ist ausgestellt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den unter **Servereinstellungen** angezeigten Namen ein. The Machine überspringt die Zertifikatsprüfung niemals.

## Verbindung entfernen

Öffne **Verbindungen**, wähle das Konto, dann **Details** und anschließend **Trennen**. The Machine liest dann keine E-Mails mehr. Bereits abgerufene E-Mails bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
