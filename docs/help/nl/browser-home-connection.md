---
title: De thuisverbinding van je browser
area: troubleshooting
summary: Laat de browser van je gehoste Machine via Tailscale je thuisinternet gebruiken, zodat websites je login accepteren.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Sommige websites, zoals LinkedIn, X en websites met een Cloudflare-controle, weigeren logins vanuit een browser in de cloud. Op je installatiepagina kun je instellen dat de browser van je gehoste Machine via Tailscale je thuisinternet gebruikt. Het is gratis, duurt ongeveer 10 minuten en het meeste gaat vanzelf.

## Instellen

1. Kies op je installatiepagina onder de browser van je Machine **Tailscale** en klik op **Inloggen bij Tailscale**. Log in of maak daar gratis een account aan.
2. Installeer Tailscale op een computer thuis die altijd aanstaat en log daar in met hetzelfde account. Gebruik geen telefoon, want die gaat in de slaapstand.
3. Stel die computer in als exitnode. Op de installatiepagina zie je welk menu je voor jouw systeem moet openen. Voer op Linux `sudo tailscale set --advertise-exit-node` uit.
4. Klik op **Openen in Tailscale** en geef toestemming: Machine-instellingen, Route-instellingen bewerken, Als exitnode gebruiken, Opslaan. Kies in hetzelfde menu **Sleutelverloop uitschakelen**.

De installatiepagina vinkt elke stap vanzelf af. Met één exitnode gebruikt je browser die meteen. Heb je er meer, kies er dan één en klik op **Deze exitnode gebruiken**.

## Controleren

Klik op **Testen**. De pagina laat zien waar het web denkt dat je browser zich bevindt: je stad en internetprovider.

## Als je computer thuis uitstaat

Dan maakt je browser rechtstreeks verbinding via je Machine. Zodra de computer weer aanstaat, loopt de verbinding weer via je thuisnetwerk. Ben je uitgelogd bij Tailscale? Klik op **Opnieuw inloggen**. Tailscale logt apparaten na 6 maanden uit, tenzij sleutelverloop is uitgeschakeld. De datum staat op de installatiepagina.

## Stoppen met gebruiken

Klik op **Niet meer gebruiken** om weer rechtstreeks verbinding te maken. Met **Ook uitloggen bij Tailscale** log je de browser van je Machine ook uit bij Tailscale. In de beheerdersconsole van Tailscale staat deze dan als Expired. Je kunt hem daar verwijderen.
