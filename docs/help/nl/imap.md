---
title: Andere e-mail (IMAP)
area: connections
summary: E-mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 94d50e5b6f908354
---
## Wat er wordt gelezen

Je inbox en je map Verzonden: de laatste 7 dagen op het moment van koppelen, daarna alle nieuwe e-mail. Nieuwe e-mail komt binnen enkele seconden op je Machine aan als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. E-mail die je verstuurt telt ook mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er wordt niets in je mailbox gewijzigd, behalve dat er een kopie wordt bewaard van wat The Machine verstuurt in je map Verzonden. E-mail wordt niet als gelezen gemarkeerd.

## Wat je ermee kunt doen

E-mail wordt alleen verstuurd nadat je op **Versturen** drukt. Dit gebeurt via de mailserver van je provider (SMTP) met hetzelfde wachtwoord. Er komt een kopie in je map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening is die uit **Instellingen**, of anders die waarmee je verstuurde e-mail eindigt.

Een emoji-reactie van Gmail kan bij de e-mail verschijnen. Met IMAP kun je geen e-mailreacties versturen.

## Koppelen

1. Open **Koppelingen** in het dashboard, kies **E-mail** en selecteer **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor mailapps een app-wachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, App-wachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, App-wachtwoorden.
- Telenet: je gewone Telenet-wachtwoord voor e-mail.
- Zoho Mail met tweestapsverificatie: een applicatiespecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: start Proton Mail Bridge op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers worden de serverinstellingen automatisch ingevuld. Staat jouw provider er niet bij? Open **Serverinstellingen** en vul de gegevens in die je provider voor mailapps opgeeft: de IMAP- en SMTP-servers, de poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-e-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Je logt daar in zonder wachtwoord. Ook servers die je invult bij Serverinstellingen vallen hieronder: Microsoft accepteert geen wachtwoorden meer van mailapps.

Heb je een Microsoft 365-adres ingevuld? Dan geeft het formulier dit aan en verschijnt **Inloggen met Microsoft** in plaats van het wachtwoordveld. Hiermee open je de Outlook-inlogpagina. Wordt je adres niet binnen enkele seconden herkend? Dan blijft het wachtwoordveld staan.

## Als de verbinding wegvalt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het app-wachtwoord is verwijderd. Koppel het account opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord** bij het versturen: er is niets verstuurd. Koppel het account opnieuw. Blijft de mailserver het wachtwoord weigeren, controleer dan de SMTP-server bij Serverinstellingen. Tot die tijd worden alleen e-mails gelezen.
- **De mailserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd. Blijft het misgaan, controleer dan de servernaam bij Serverinstellingen.
- Het certificaat van de mailserver is voor een andere naam: bij gedeelde hosting reageert de server vaak met zijn eigen servernaam. Vul de getoonde naam in bij Serverinstellingen. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, selecteer het account en kies **Details** en vervolgens **Ontkoppelen**. E-mails worden dan niet meer gelezen. Wat al is opgehaald, blijft bewaard. Verwijder het app-wachtwoord ook bij je provider.
