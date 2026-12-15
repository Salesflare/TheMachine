---
title: The Machine op je eigen computer gebruiken
area: getting-started
summary: Installeer de opensource-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 7c700fa3ff9a84aa
---
Gebruik The Machine gratis op je eigen computer. De app is opensource (AGPL) en je gegevens blijven bij jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de opensource-agent waarop The Machine draait. De installer biedt aan om OpenClaw te installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen 25.
- Tailscale, om het dashboard vanaf je telefoon te openen.
- Een gewoon gebruikersaccount, geen root.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft ingesteld. Daarna wordt `./install.sh` uitgevoerd.

Al ingelogd bij Claude Code met een betaald Claude-abonnement? De installer vraagt of je Machine het mag gebruiken, zodat je niet opnieuw bij een model hoeft in te loggen.

De installer vindt je accounts, koppelt ze één voor één en toont een voorbeeld van afgelopen week voordat er iets wordt ingeschakeld.

## Na de installatie

- Je mail koppelen: klik bovenaan bij **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Heb je geen account, dan staat **Je eigen app gebruiken** er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Mail en agenda worden samen gekoppeld.
- Andere bronnen: **Koppelingen**, daarna het type bron. Je eigen Google-client of Entra-app: voer `assistant connect` uit in een terminal.
- Controleer alles met `assistant doctor`. Voor elk probleem wordt een oplossing weergegeven.
- De installer installeert de nieuwste ondertekende release en werkt zichzelf elke nacht bij, alleen met ondertekende releases en wanneer er niets actief is. Op Linux en Windows gebeurt dit via een systeemtimer, op een Mac via een achtergrondtaak. Heeft je Mac de nacht slapend doorgebracht, dan wordt hij bijgewerkt zodra hij weer actief is. Als een update mislukt of je Machine al een week niet is bijgewerkt, krijg je daar een to-do over. Wil je liever handmatig bijwerken, stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel hem aan je account en de telefoonapp opent hem nadat je bent ingelogd. De installer biedt dit aan het einde aan. Later kun je `assistant pair` uitvoeren. Maak dit ongedaan met `assistant unpair`.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
