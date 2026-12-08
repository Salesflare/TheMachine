---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, zum Beispiel iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## Was gelesen wird

Dein Posteingang und dein Gesendet-Ordner: beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb weniger Sekunden, wenn dein Anbieter das unterstützt (die meisten tun es), sonst innerhalb von 5 Minuten. Auch E-Mails, die du sendest, zählen dazu. So lernt sie, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts verändert, außer dass eine Kopie der E-Mails, die The Machine sendet, in deinem Gesendet-Ordner abgelegt wird. E-Mails werden nicht als gelesen markiert.

## Was sie kann

Sie sendet E-Mails erst, wenn du auf **Senden** drückst, über den Mailserver deines Anbieters (SMTP) und mit demselben Passwort. Eine Kopie wird in deinem Gesendet-Ordner abgelegt. Antworten bleiben im selben Thread. Als Signatur verwendet sie die aus den **Einstellungen**, oder, wenn keine vorhanden ist, die Signatur am Ende deiner gesendeten E-Mails.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail** aus.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Drücke auf **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle eins in den Kontoeinstellungen deines Anbieters:

- iCloud: ein app-spezifisches Passwort auf account.apple.com.
- Yahoo: Account security, Generate app password.
- Fastmail: Settings, Privacy and security, App passwords.
- Telenet: dein normales Telenet-Mailpasswort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort in deinem Zoho-Konto unter Security.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das dort angezeigte Passwort. Das funktioniert nur, wenn The Machine ebenfalls auf diesem Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem.

Für die meisten Anbieter werden die Servereinstellungen automatisch ausgefüllt. Dein Anbieter wird nicht gefunden? Öffne **Servereinstellungen** und gib die Angaben deines Anbieters für Mail-Apps ein: die IMAP- und SMTP-Server, ihre Ports und die Sicherheitsmethode (SSL/TLS oder STARTTLS). The Machine verbindet sich nie ohne TLS.

Verwendest du Gmail oder Microsoft-Mail, auch mit eigener Domain? Wähle stattdessen **Gmail** oder **Outlook** aus. Die Anmeldung funktioniert dort ohne Passwort. Auch Server, die du unter **Servereinstellungen** eingibst, werden dort verwendet. Microsoft akzeptiert keine Passwörter von Mail-Apps mehr.

Du hast eine Adresse von Microsoft 365 eingegeben? Das Formular weist darauf hin und zeigt statt des Passwortfelds **Mit Microsoft anmelden** an. Dadurch wird die Outlook-Anmeldung geöffnet. Wird Microsoft nicht innerhalb weniger Sekunden gefunden? Dann bleibt das Passwortformular verfügbar.

## Wenn es nicht mehr funktioniert

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort beim Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wird das Passwort weiterhin abgelehnt, überprüfe den SMTP-Server unter **Servereinstellungen**. Bis dahin liest sie nur E-Mails.
- **Der Mailserver war nicht erreichbar**: The Machine versucht es automatisch erneut. Schlägt es weiterhin fehl, überprüfe den Servernamen unter **Servereinstellungen**.
- **Das Zertifikat des Mailservers gilt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft mit seinem eigenen Namen. Gib den unter **Servereinstellungen** angezeigten Namen ein. The Machine überspringt die Zertifikatsprüfung nie.

## Entfernen

Öffne **Verbindungen**, wähle das Konto aus und tippe auf **Details** und dann auf **Trennen**. Das Konto wird nicht mehr gelesen, und bereits importierte Inhalte bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
