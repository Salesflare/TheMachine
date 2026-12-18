---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, zum Beispiel iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## Was gelesen wird

Dein Posteingang und dein Gesendet-Ordner: beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb weniger Sekunden, wenn dein Anbieter das unterstützt (die meisten tun das), sonst innerhalb von 5 Minuten. Auch deine gesendeten E-Mails zählen, damit sie lernt, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts geändert, außer dass eine Kopie der von The Machine gesendeten E-Mails in deinem Gesendet-Ordner abgelegt wird. E-Mails werden nicht als gelesen markiert.

Auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, speichert sie als Wissen, niemals als Aufgabe. Siehe [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie kann

Sie sendet E-Mails nur mit deiner Zustimmung über den Mailserver (SMTP) deines Anbieters und verwendet dafür dasselbe Passwort. Eine Kopie wird in deinem Gesendet-Ordner abgelegt. Antworten bleiben im selben Thread. Als Signatur verwendet sie die aus den Einstellungen oder, falls keine hinterlegt ist, die Signatur am Ende deiner gesendeten E-Mails.

Eine Gmail-Reaktion mit Emoji kann in der E-Mail angezeigt werden. Über IMAP lassen sich keine E-Mail-Reaktionen senden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Klicke auf **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle eines in den Kontoeinstellungen deines Anbieters:

- iCloud: ein anwendungsspezifisches Passwort auf account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: dein normales Telenet-Mail-Passwort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort unter Security in deinem Zoho-Konto.
- Proton Mail: Starte Proton Mail Bridge auf demselben Computer und verwende das dort angezeigte Passwort. Das funktioniert nur, wenn The Machine ebenfalls auf diesem Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Für die meisten Anbieter sind die Servereinstellungen bereits eingetragen. Ist dein Anbieter nicht dabei? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps bereitstellt: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitseinstellung (SSL/TLS oder STARTTLS). The Machine verbindet sich niemals ohne TLS.

Verwendest du Gmail oder Microsoft-Mail, auch mit deiner eigenen Domain? Wähle stattdessen **Gmail** oder **Outlook**. Dort meldest du dich ohne Passwort an. Auch Server, die du unter **Servereinstellungen** einträgst, werden dorthin übernommen: Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Hast du eine Adresse bei Microsoft 365 eingegeben? Das Formular erkennt sie und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Dadurch wird die Outlook-Anmeldung geöffnet. Wird die Adresse nicht innerhalb weniger Sekunden erkannt, bleibt das Passwortformular verfügbar.

## Wenn die Verbindung abbricht

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort beim Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wenn das Passwort weiterhin abgelehnt wird, prüfe den SMTP-Server unter **Servereinstellungen**. Bis dahin liest sie nur E-Mails.
- **Der Mailserver war nicht erreichbar**: Sie versucht es automatisch erneut. Wenn die Verbindung weiterhin fehlschlägt, prüfe den Servernamen unter **Servereinstellungen**.
- **Das Zertifikat des Mailservers gilt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den angezeigten Namen unter **Servereinstellungen** ein. The Machine überspringt niemals die Zertifikatsprüfung.

## Verbindung entfernen

Öffne **Verbindungen**, wähle das Konto und dann **Details** > **Trennen**. Sie liest keine E-Mails mehr, und bereits übernommene Inhalte bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
