---
title: Andere e-mail (IMAP)
area: connections
summary: E-mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: machine/sources/imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 317aed59bd1697b4
---
## Wat hij leest

Je inbox en de map Verzonden: de laatste 7 dagen wanneer je koppelt, daarna alle nieuwe e-mail. Nieuwe e-mail komt binnen enkele seconden op je Machine binnen als je provider dat ondersteunt (de meeste doen dat), anders binnen 5 minuten. E-mail die je verstuurt telt ook mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er wordt niets in je mailbox gewijzigd, behalve dat er een kopie van e-mail die The Machine verstuurt in je map Verzonden komt. E-mail wordt niet als gelezen gemarkeerd.

Hij bewaart ook de tekst uit pdf-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, als kennis en nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat hij kan doen

Hij verstuurt alleen e-mail met jouw toestemming, via de mailserver (SMTP) van je provider en met hetzelfde wachtwoord. Er komt een kopie in je map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening is die uit Instellingen, of anders de handtekening onderaan je verzonden e-mail.

Een emoji-reactie uit Gmail kan bij de e-mail verschijnen. Met IMAP kun je geen e-mailreacties versturen.

## Koppelen

1. Open in het dashboard **Koppelingen**, dan **E-mail**, en kies **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor mailapps een appwachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, Appwachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, Appwachtwoorden.
- Telenet: je gewone Telenet-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een applicatiespecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: start Proton Mail Bridge op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers zijn de serverinstellingen al ingevuld. Kun je die van jou niet vinden? Open **Serverinstellingen** en vul de gegevens in die je provider voor mailapps geeft: de IMAP- en SMTP-servers, de poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Je logt daarbij in zonder wachtwoord. Ook de servers die je invult bij Serverinstellingen worden daar gebruikt: Microsoft accepteert geen wachtwoorden meer van mailapps.

Heb je een adres van Microsoft 365 ingevuld? Het formulier geeft dat aan en toont **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je de Outlook-login. Wordt het adres niet binnen enkele seconden herkend? Dan blijft het wachtwoordformulier staan.

## Als het niet meer werkt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het appwachtwoord is verwijderd. Koppel opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord voor verzenden**: er is niets verstuurd. Koppel opnieuw. Blijft de mailserver het wachtwoord weigeren, controleer dan de SMTP-server bij Serverinstellingen. Tot die tijd leest hij alleen e-mail.
- Bij een mislukte verzending wordt een adres genoemd: je mailserver heeft het geweigerd, dus er is naar niemand iets verstuurd. Pas dat adres aan of verwijder het en verstuur de e-mail opnieuw.
- **De mailserver accepteert de e-mail nu niet**: hij heeft het een uur lang geprobeerd, maar er is niets verstuurd. Tik later op **Opnieuw versturen**.
- **De mailserver was niet bereikbaar**: hij probeert het automatisch opnieuw. Blijft het misgaan, controleer dan de servernaam bij Serverinstellingen.
- **Het certificaat van de mailserver is voor** een andere naam: bij gedeelde hosting antwoordt de server vaak met zijn eigen servernaam. Vul de getoonde naam in bij Serverinstellingen. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, kies het account, tik op **Details** en daarna op **Ontkoppelen**. Hij stopt met lezen en wat hij al heeft opgehaald, blijft staan. Verwijder ook het appwachtwoord bij je provider.
