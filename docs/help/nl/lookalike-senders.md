---
title: Afzenders die zich voordoen als iemand anders
area: security
summary: Mail van een adres dat lijkt op dat van iemand met wie je contact hebt, wordt gemarkeerd bij de bijbehorende to-do. Concepten worden nooit naar dat adres gestuurd.
covers: lookalike-senders
code: machine/people/lookalike.py, dashboard/todos-cards.js
order: 5
keywords: phishing, fake address, spoof, scam, impersonation, lookalike domain, fraud
translated: ba66ff211a6befc6
---
## Wat wordt herkend

Sommige oplichtingsmails komen van een adres dat lijkt op een adres dat je kent: `examp1e.com` in plaats van `example.com`, `example-billing.com`, één letter verschil of twee letters omgewisseld. The Machine vergelijkt het domein van elke afzender met de domeinen waarmee je al contact hebt.

Van twee afzenders die op elkaar lijken, is degene aan wie je hebt geschreven, met wie je hebt afgesproken of die je zelf hebt ingesteld de echte, ook als de andere als eerste schreef. Als geen van beide zich op die manier onderscheidt, is de nieuwste de lookalike.

Dezelfde naam met een andere extensie, zoals `example.nl` naast `example.com`, hoort bij dezelfde organisatie en is geen lookalike. Gratis mail zoals gmail.com telt nooit mee.

## Bij een to-do

Bij een to-do over zo'n bericht staat duidelijk wat er aan de hand is, bijvoorbeeld: "Dit is Alex niet. Het komt van examp1e.com, niet van example.com." De afzender wordt getoond als alleen het e-mailadres, zonder foto of link naar de persoon die wordt nagebootst.

## Wat The Machine niet doet

- Hij geeft een lookalike-afzender nooit een rol in je Graph en maakt van diens domein nooit de organisatie van een project.
- Hij voegt die afzender nooit samen met de persoon die wordt nagebootst, zelfs niet als ze onder dezelfde naam in hetzelfde gesprek schrijven, en stelt die afzender nooit voor bij **Zelfde persoon?**.
- Een antwoord dat hij opstelt, gaat naar het geregistreerde adres, niet naar dat van de lookalike.

Je eigen keuze is altijd leidend: je kunt die afzender nog steeds een rol geven, ermee samenvoegen of naar elk adres schrijven.
