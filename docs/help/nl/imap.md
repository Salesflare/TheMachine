---
title: Andere e-mail (IMAP)
area: connections
summary: Mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: c79df568c98adee5
---
## Wat er wordt gelezen

Je inbox en map Verzonden: de laatste 7 dagen op het moment dat je koppelt, en daarna alle nieuwe mail. Nieuwe mail komt binnen enkele seconden op je Machine aan als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. Ook mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er wordt niets in je mailbox gewijzigd, behalve dat er een kopie van wat The Machine verstuurt in je map Verzonden komt. Mail wordt niet als gelezen gemarkeerd.

## Wat je ermee kunt doen

Er wordt alleen e-mail verstuurd nadat je op **Versturen** drukt, via de mailserver van je provider (SMTP) en met hetzelfde wachtwoord. Er komt een kopie in je map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening is die uit Instellingen, of anders die waarmee je verstuurde mail eindigt.

## Koppelen

1. Open **Koppelingen** in het dashboard, kies **E-mail** en daarna **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor mailapps een app-wachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, App-wachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, App-wachtwoorden.
- Telenet: je gewone Telenet-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een applicatiespecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: gebruik Proton Mail Bridge op dezelfde computer en vul het wachtwoord in dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers worden de serverinstellingen automatisch ingevuld. Staat die van jou er niet bij? Open **Serverinstellingen** en vul de gegevens in die je provider voor mailapps opgeeft: de IMAP- en SMTP-servers, de poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Daarvoor log je in zonder wachtwoord. Ook de servers die je invult bij Serverinstellingen worden daar gebruikt: Microsoft accepteert geen wachtwoorden van mailapps meer.

Heb je een adres van Microsoft 365 ingevuld? Dan geeft het formulier dat aan en verschijnt **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je het inlogscherm van Outlook. Wordt het adres niet binnen een paar seconden herkend? Dan blijft het wachtwoordformulier staan.

## Als de verbinding stopt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het app-wachtwoord is verwijderd. Koppel opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord** bij het versturen: er is niets verstuurd. Koppel opnieuw. Weigert de server het wachtwoord opnieuw, controleer dan de SMTP-server bij Serverinstellingen. Tot die tijd leest The Machine alleen mail.
- **De mailserver was niet bereikbaar**: The Machine probeert het vanzelf opnieuw. Blijft het misgaan, controleer dan de servernaam bij Serverinstellingen.
- Het certificaat van de mailserver is voor **een andere naam**: bij gedeelde hosting antwoordt de server vaak met zijn eigen naam. Vul de naam in die bij Serverinstellingen wordt getoond. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, kies het account en daarna **Details** en **Ontkoppelen**. The Machine stopt met lezen, maar wat hij al heeft opgehaald blijft staan. Verwijder ook het app-wachtwoord bij je provider.
