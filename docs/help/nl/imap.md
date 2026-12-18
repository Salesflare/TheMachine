---
title: Andere e-mail (IMAP)
area: connections
summary: E-mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: f2c704a3ee11c221
---
## Wat er wordt gelezen

Je inbox en de map Verzonden: de laatste 7 dagen wanneer je koppelt, daarna alle nieuwe e-mail. Nieuwe e-mail komt binnen enkele seconden op je Machine binnen als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. Ook e-mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er verandert niets in je mailbox, behalve dat er een kopie wordt opgeslagen van wat The Machine verstuurt in de map Verzonden. E-mail wordt niet gemarkeerd als gelezen.

De tekst in PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt ook bewaard als kennis, nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat je ermee kunt doen

E-mail wordt alleen met jouw toestemming verstuurd, via de mailserver van je provider (SMTP) met hetzelfde wachtwoord. Er wordt een kopie opgeslagen in de map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening komt uit Instellingen, of anders uit het einde van je verzonden e-mail.

Een emoji-reactie van Gmail kan bij de e-mail worden weergegeven. Met IMAP kun je geen e-mailreacties versturen.

## Koppelen

1. Open in het dashboard **Koppelingen** en daarna **E-mail**, en kies **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor e-mailapps een app-wachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, App-wachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, App-wachtwoorden.
- Telenet: je gewone Telenet-e-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een applicatiespecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: voer Proton Mail Bridge uit op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers worden de serverinstellingen automatisch ingevuld. Staat die van jou er niet bij? Open **Serverinstellingen** en vul de gegevens in die je provider voor e-mailapps opgeeft: de IMAP- en SMTP-servers, hun poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Je logt daar in zonder wachtwoord. Ook de servers die je bij Serverinstellingen invult, horen daar thuis: Microsoft accepteert geen wachtwoorden meer van e-mailapps.

Heb je een adres van Microsoft 365 ingevuld? Het formulier herkent dit en toont **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je de Outlook-login. Wordt dit niet binnen enkele seconden herkend? Dan blijft het wachtwoordformulier staan.

## Als de verbinding wegvalt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het app-wachtwoord is verwijderd. Koppel het account opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord bij het versturen**: er is niets verstuurd. Koppel het account opnieuw. Blijft de mailserver het wachtwoord weigeren, controleer dan de SMTP-server bij Serverinstellingen. Tot die tijd wordt e-mail alleen gelezen.
- **De mailserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd. Blijft het misgaan, controleer dan de servernaam bij Serverinstellingen.
- **Het certificaat van de mailserver is voor** een andere naam: bij gedeelde hosting reageert de server vaak met zijn eigen servernaam. Vul de naam in die bij Serverinstellingen wordt getoond. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, kies het account, tik op **Details** en vervolgens op **Ontkoppelen**. E-mail wordt dan niet meer gelezen, maar wat al is opgehaald blijft staan. Verwijder ook het app-wachtwoord bij je provider.
