---
title: Andere e-mail (IMAP)
area: connections
summary: Mail van elke provider met IMAP, zoals iCloud, Yahoo, Fastmail, Telenet of je eigen domein.
covers: connector:imap
code: imap_mail.py, smtp_mail.py, imap_presets.py, machine/sources/imap_setup.py
order: 13
translated: 6236ae213c0f5607
---
## Wat wordt gelezen

Je inbox en map Verzonden: de laatste 7 dagen op het moment dat je koppelt, en daarna alle nieuwe mail. Nieuwe mail komt binnen enkele seconden op je Machine aan als je provider dit ondersteunt (de meeste doen dat), anders binnen 5 minuten. Ook mail die je verstuurt telt mee, zodat hij leert hoe je schrijft en wat je hebt beloofd. Andere mappen worden niet gelezen.

Er wordt niets in je mailbox veranderd, behalve dat er een kopie van wat The Machine verstuurt in je map Verzonden komt. Mail wordt niet als gelezen gemarkeerd.

Ook de tekst in pdf-, Word-, Excel- en PowerPoint-bestanden die aan je e-mail zijn toegevoegd, wordt bewaard als kennis, nooit als to-do. Bekijk [Bestanden in je e-mail](gmail.md#files-in-your-email).

## Wat kan ermee

E-mail wordt alleen met jouw toestemming verstuurd, via de mailserver van je provider (SMTP) en met hetzelfde wachtwoord. Er komt een kopie in je map Verzonden. Antwoorden blijven in dezelfde thread en je handtekening is die uit Instellingen, of anders die aan het einde van je verzonden mail.

Een emoji-reactie in Gmail kan bij de e-mail verschijnen. Met IMAP kun je geen e-mailreacties versturen.

## Koppelen

1. Open het dashboard, ga naar **Koppelingen** en vervolgens **E-mail**, en kies **Andere e-mail**.
2. Vul je e-mailadres en wachtwoord in.
3. Druk op **Koppelen**.

Veel providers vereisen voor mailapps een app-wachtwoord in plaats van je gewone wachtwoord. Maak er een aan in de accountinstellingen van je provider:

- iCloud: een app-specifiek wachtwoord op account.apple.com.
- Yahoo: Accountbeveiliging, App-wachtwoord genereren.
- Fastmail: Instellingen, Privacy en beveiliging, App-wachtwoorden.
- Telenet: je gewone Telenet-mailwachtwoord.
- Zoho Mail met tweestapsverificatie: een toepassingsspecifiek wachtwoord in je Zoho-account, onder Beveiliging.
- Proton Mail: start Proton Mail Bridge op dezelfde computer en gebruik het wachtwoord dat Bridge toont. Dit werkt alleen met The Machine op diezelfde computer. The Machine toont de vingerafdruk van het Bridge-certificaat en vertrouwt alleen dat certificaat.

Voor de meeste providers zijn de serverinstellingen al ingevuld. Staat jouw provider er niet bij? Open **Serverinstellingen** en vul in wat je provider opgeeft voor mailapps: de IMAP- en SMTP-servers, hun poorten en de beveiliging (SSL/TLS of STARTTLS). The Machine maakt nooit verbinding zonder TLS.

Gebruik je Gmail of Microsoft-mail, ook op je eigen domein? Kies dan **Gmail** of **Outlook**. Daar log je in zonder wachtwoord. Ook hun servers kun je invullen bij Serverinstellingen: Microsoft accepteert geen wachtwoorden meer van mailapps.

Heb je een adres van Microsoft 365 ingevuld? Dan geeft het formulier dat aan en verschijnt **Inloggen met Microsoft** in plaats van het wachtwoordveld. Daarmee open je de Outlook-login. Wordt het adres niet binnen enkele seconden herkend? Dan blijft het wachtwoordveld staan.

## Als het niet meer werkt

- **De mailserver weigerde het wachtwoord**: je hebt het gewijzigd of het app-wachtwoord is verwijderd. Koppel het account opnieuw met het nieuwe wachtwoord.
- **De mailserver weigerde het wachtwoord voor het versturen**: er is niets verstuurd. Koppel het account opnieuw. Blijft de mailserver het wachtwoord weigeren, controleer dan de SMTP-server bij **Serverinstellingen**. Tot die tijd wordt mail alleen gelezen.
- Bij een mislukte verzending wordt een adres genoemd: je mailserver heeft het geweigerd, dus er is naar niemand iets verstuurd. Corrigeer of verwijder dat adres en verstuur de mail opnieuw.
- **De mailserver accepteert het nu niet**: er is een uur lang geprobeerd, maar er is niets verstuurd. Tik later op **Opnieuw versturen**.
- **De mailserver was niet bereikbaar**: er wordt automatisch opnieuw geprobeerd. Blijft het misgaan, controleer dan de servernaam bij **Serverinstellingen**.
- **Het certificaat van de mailserver is bedoeld voor** een andere naam: bij gedeelde hosting reageert de server vaak met zijn eigen servernaam. Vul de naam in die bij **Serverinstellingen** staat. The Machine slaat de certificaatcontrole nooit over.

## Verwijderen

Open **Koppelingen**, kies het account en tik op **Details** en daarna op **Ontkoppelen**. Mail wordt niet meer gelezen, maar wat al is binnengehaald blijft bewaard. Verwijder ook het app-wachtwoord bij je provider.
