---
title: Andere e-mail (IMAP)
area: connections
summary: Mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f1b7e47f23568b5a
---
## Wat wordt gelezen

Je inbox en de map Verzonden: de laatste 7 dagen wanneer je koppelt, en daarna alle nieuwe mail. Nieuwe mail komt binnen enkele seconden op je Machine aan als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. Mail die je verstuurt telt ook mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen leest hij niet.

Er verandert niets in je mailbox, behalve dat er een kopie van wat The Machine verstuurt in de map Verzonden komt. Mail wordt niet als gelezen gemarkeerd.

Ook de tekst uit PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, bewaart hij als kennis, nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat het kan doen

Hij verstuurt e-mail pas nadat je op **Versturen** drukt, via de mailserver (SMTP) van je provider en met hetzelfde wachtwoord. Er komt een kopie in de map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening komt uit **Instellingen**, of anders uit het einde van een e-mail die je hebt verstuurd.

Een emoji-reactie van Gmail kan bij de e-mail verschijnen. Met IMAP kun je geen reacties op e-mail versturen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **E-mail**, en kies **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor mailapps een appwachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, Appwachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, Appwachtwoorden.
- Telenet: je gewone Telenet-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een applicatiespecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: start Proton Mail Bridge op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen als The Machine op diezelfde computer staat. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers zijn de serverinstellingen al ingevuld. Staat die van jou er niet bij? Open **Serverinstellingen** en vul de gegevens in die je provider voor mailapps opgeeft: de IMAP- en SMTP-servers, hun poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Je kunt daar inloggen zonder wachtwoord. Ook hun servers horen thuis in **Serverinstellingen**: Microsoft accepteert geen wachtwoorden meer van mailapps.

Heb je een Microsoft 365-adres ingevuld? Het formulier herkent dat en toont **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je het Outlook-inlogscherm. Wordt het adres niet binnen een paar seconden herkend? Dan blijft het wachtwoordformulier staan.

## Als het niet meer werkt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het appwachtwoord is verwijderd. Koppel het account opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord voor het versturen**: er is niets verstuurd. Koppel het account opnieuw. Blijft de mailserver het wachtwoord weigeren, controleer dan de SMTP-server in **Serverinstellingen**. Tot die tijd kan hij alleen mail lezen.
- **De mailserver was niet bereikbaar**: The Machine probeert het zelf opnieuw. Blijft het misgaan, controleer dan de servernaam in **Serverinstellingen**.
- **Het certificaat van de mailserver is voor** een andere naam: bij gedeelde hosting geeft de server vaak zijn eigen servernaam door. Vul de naam in die bij **Serverinstellingen** staat. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, open het account, kies **Details** en daarna **Ontkoppelen**. The Machine stopt met lezen en wat hij al heeft opgehaald, blijft staan. Verwijder ook het appwachtwoord bij je provider.
