---
title: Andere e-mail (IMAP)
area: connections
summary: E-mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, machine/sending/smtp_mail.py, machine/sources/imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 66c4ef3e3147267a
---
## Wat wordt gelezen

Je inbox en map Verzonden: de laatste 7 dagen wanneer je koppelt, daarna alle nieuwe mail. Nieuwe mail komt binnen enkele seconden op je Machine aan als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. Mail die je verstuurt telt ook mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er wordt niets in je mailbox veranderd, behalve dat er een kopie komt van wat The Machine verstuurt in je map Verzonden. Mail wordt niet als gelezen gemarkeerd.

Ook de tekst van PDF-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn gekoppeld, wordt bewaard als kennis, nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat kan het doen

E-mail wordt alleen met je goedkeuring verstuurd, via de mailserver van je provider (SMTP) met hetzelfde wachtwoord. Er komt een kopie in je map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening komt uit **Instellingen**, of anders uit de afsluiting van je verstuurde mail.

Een Gmail-reactie met emoji kan bij de e-mail verschijnen. Met IMAP kun je geen e-mailreacties versturen.

## Koppelen

1. Open in het dashboard **Koppelingen**, daarna **E-mail**, en kies **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor e-mailapps een app-wachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, App-wachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, App-wachtwoorden.
- Telenet: je gewone Telenet-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een app-specifiek wachtwoord in je Zoho-account, bij Beveiliging.
- Proton Mail: start Proton Mail Bridge op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het certificaat van Bridge en vertrouwt alleen dat certificaat.

Voor de meeste providers worden de serverinstellingen automatisch ingevuld. Staat die van jou er niet bij? Open **Serverinstellingen** en vul de gegevens in die je provider voor e-mailapps opgeeft: de IMAP- en SMTP-servers, hun poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Je logt daarbij in zonder wachtwoord. De servers die je invult bij Serverinstellingen worden daar ook gebruikt: Microsoft accepteert geen wachtwoorden meer van e-mailapps.

Heb je een Microsoft 365-adres ingevuld? Het formulier herkent dit en toont **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je de Outlook-login. Wordt het adres niet binnen enkele seconden herkend? Dan blijft het wachtwoordveld staan.

## Als het niet meer werkt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het app-wachtwoord is verwijderd. Koppel het opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord** bij het versturen: er is niets verstuurd. Koppel opnieuw. Blijft de server het weigeren, controleer dan de SMTP-server bij Serverinstellingen. Tot die tijd leest hij alleen mail.
- Staat er een adres bij een mislukte verzending? Je mailserver heeft het geweigerd, dus er is naar niemand iets verstuurd. Corrigeer of verwijder dat adres en verstuur de mail opnieuw.
- **De mailserver accepteert de mail op dit moment niet**: er is een uur lang geprobeerd, maar er is niets verstuurd. Tik later op **Opnieuw versturen**.
- **De mailserver was niet bereikbaar**: The Machine probeert het zelf opnieuw. Blijft het mislukken, controleer dan de servernaam bij Serverinstellingen.
- **Het certificaat van de mailserver is bedoeld voor** een andere naam: bij gedeelde hosting reageert de server vaak met zijn eigen servernaam. Vul de getoonde naam in bij Serverinstellingen. The Machine slaat de certificaatcontrole nooit over.

## Ontkoppelen

Open **Koppelingen**, kies het account, tik op **Details** en daarna op **Ontkoppelen**. Hij stopt met lezen en wat al is binnengehaald, blijft staan. Verwijder ook het app-wachtwoord bij je provider.
