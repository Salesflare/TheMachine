---
title: Andere E-Mail (IMAP)
area: connections
summary: E-Mails von jedem Anbieter mit IMAP, zum Beispiel iCloud, Yahoo, Fastmail, Telenet oder deiner eigenen Domain.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## Was sie liest

Deinen Posteingang und deinen Gesendet-Ordner: beim Verbinden die letzten 7 Tage, danach alle neuen E-Mails. Neue E-Mails erreichen deine Machine innerhalb weniger Sekunden, wenn dein Anbieter das unterstützt (die meisten tun es), andernfalls innerhalb von 5 Minuten. Auch von dir gesendete E-Mails zählen. So lernt sie, wie du schreibst und was du versprochen hast. Andere Ordner werden nicht gelesen.

In deinem Postfach wird nichts verändert, außer dass eine Kopie der von The Machine gesendeten E-Mails in deinem Gesendet-Ordner abgelegt wird. E-Mails werden nicht als gelesen markiert.

Sie behält auch den Text von PDF-, Word-, Excel- und PowerPoint-Dateien, die an deine E-Mails angehängt sind, als Wissen, niemals als Aufgabe. Weitere Infos: [Dateien in deinen E-Mails](gmail.md#files-in-your-email).

## Was sie kann

Sie versendet E-Mails nur mit deiner Zustimmung über den Mailserver deines Anbieters (SMTP) und mit demselben Passwort. Eine Kopie wird in deinem Gesendet-Ordner abgelegt. Antworten bleiben im selben E-Mail-Verlauf. Deine Signatur stammt aus den Einstellungen oder, falls dort keine hinterlegt ist, aus deinen gesendeten E-Mails.

Eine Gmail-Emoji-Reaktion kann in der E-Mail angezeigt werden. Über IMAP lassen sich keine E-Mail-Reaktionen senden.

## Verbinden

1. Öffne im Dashboard **Verbindungen**, dann **E-Mail**, und wähle **Andere E-Mail**.
2. Gib deine E-Mail-Adresse und dein Passwort ein.
3. Klicke auf **Verbinden**.

Viele Anbieter verlangen für Mail-Apps ein App-Passwort statt deines normalen Passworts. Erstelle eines in deinen Kontoeinstellungen beim Anbieter:

- iCloud: ein app-spezifisches Passwort auf account.apple.com.
- Yahoo: unter „Kontosicherheit“ ein App-Passwort erstellen.
- Fastmail: „Einstellungen“, „Datenschutz und Sicherheit“, „App-Passwörter“.
- Telenet: dein normales Telenet-Mail-Passwort.
- Zoho Mail mit Zwei-Faktor-Authentifizierung: ein anwendungsspezifisches Passwort unter „Sicherheit“ in deinem Zoho-Konto.
- Proton Mail: Führe Proton Mail Bridge auf demselben Computer aus und verwende das Passwort, das Bridge anzeigt. Das funktioniert nur, wenn The Machine auf demselben Computer läuft. The Machine zeigt den Fingerabdruck des Bridge-Zertifikats an und vertraut nur diesem Zertifikat.

Für die meisten Anbieter werden die Servereinstellungen automatisch ausgefüllt. Wird dein Anbieter nicht gefunden? Öffne **Servereinstellungen** und gib die Angaben ein, die dein Anbieter für Mail-Apps bereitstellt: IMAP- und SMTP-Server, deren Ports und die Sicherheitseinstellung (SSL/TLS oder STARTTLS). The Machine verbindet sich nie ohne TLS.

Verwendest du Gmail oder Microsoft-Mail, auch mit deiner eigenen Domain? Wähle stattdessen **Gmail** oder **Outlook**. Dort meldest du dich ohne Passwort an. Auch Server, die du unter „Servereinstellungen“ eingibst, gehören dazu: Microsoft akzeptiert keine Passwörter mehr von Mail-Apps.

Hast du eine Microsoft-365-Adresse eingegeben? Das Formular weist dich darauf hin und zeigt anstelle des Passwortfelds **Mit Microsoft anmelden**. Damit öffnet sich die Outlook-Anmeldung. Wird die Adresse nicht innerhalb weniger Sekunden erkannt? Dann bleibt das Passwortfeld angezeigt.

## Wenn es nicht mehr funktioniert

- **Der Mailserver hat das Passwort abgelehnt**: Du hast es geändert oder das App-Passwort wurde entfernt. Verbinde das Konto erneut mit dem neuen Passwort.
- **Der Mailserver hat das Passwort zum Senden abgelehnt**: Es wurde nichts gesendet. Verbinde das Konto erneut. Wird das Passwort weiterhin abgelehnt, überprüfe den SMTP-Server unter „Servereinstellungen“. Bis dahin liest sie nur E-Mails.
- Bei einem fehlgeschlagenen Versand wird eine Adresse angezeigt: Dein Mailserver hat sie abgelehnt, deshalb wurde nichts an irgendwen gesendet. Korrigiere oder entferne die Adresse und versende die E-Mail erneut.
- **Der Mailserver nimmt sie gerade nicht an**: The Machine hat es eine Stunde lang versucht, aber nichts gesendet. Tippe später auf **Erneut senden**.
- **Der Mailserver war nicht erreichbar**: The Machine versucht es automatisch erneut. Schlägt es weiterhin fehl, überprüfe den Servernamen unter „Servereinstellungen“.
- **Das Zertifikat des Mailservers gilt für** einen anderen Namen: Bei Shared Hosting antwortet der Server oft unter seinem eigenen Namen. Gib den angezeigten Namen unter „Servereinstellungen“ ein. The Machine überspringt niemals die Zertifikatsprüfung.

## Konto entfernen

Öffne **Verbindungen**, wähle das Konto und dann **Details** und **Trennen**. The Machine liest dann keine E-Mails mehr. Bereits abgerufene E-Mails bleiben erhalten. Entferne auch das App-Passwort bei deinem Anbieter.
