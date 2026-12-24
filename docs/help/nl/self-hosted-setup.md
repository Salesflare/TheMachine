---
title: Draai The Machine op je eigen computer
area: getting-started
summary: Installeer de open-sourceapp op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: f328ea1bbbfda86a
---
Gebruik The Machine gratis op je eigen computer. De broncode is open source (AGPL) en je gegevens blijven van jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder terminal.

## Wat je nodig hebt

- Een AI: je ChatGPT- of Claude-abonnement, of een API-sleutel.
- Python 3.12 of nieuwer en Node.js 24 (24.16 of nieuwer) of 26.1 of nieuwer, niet 25.
- Tailscale, om je dashboard op je telefoon te openen.
- Een normaal gebruikersaccount, geen rootaccount.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.the-machine/app`
2. `cd ~/.the-machine/app && ./install.sh`

Op Windows (bèta) draait hij in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft geïnstalleerd. Daarna wordt `./install.sh` uitgevoerd.

Ben je daar al ingelogd bij Claude Code met een betaald Claude-abonnement? De installer vraagt of je Machine dit mag gebruiken, zodat je niet opnieuw bij een model hoeft in te loggen. Anders kies je je AI in het dashboard: zie [Je AI kiezen](choose-your-ai.md).

Gebruik je OpenClaw al op die computer? Dan werkt je Machine ermee en gebruikt hij het model en de login daarvan.

De installer vindt je accounts, koppelt ze een voor een en laat een voorbeeld van de afgelopen week zien voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je e-mail: druk bovenaan **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Zonder account staat **Je eigen app gebruiken** er direct onder.
- Druk daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je e-mail en agenda worden tegelijk gekoppeld.
- Als je het voorbeeld hebt overgeslagen, begint je Machine aan de eerste scan zodra je AI een korte test doorstaat en de eerste e-mail binnen is. **To-do's** toont de voortgang en daarna wat hij heeft gelezen.
- Andere bronnen: **Koppelingen**, daarna het type bron. Voor je eigen Google-client of Entra-app: voer `assistant connect` uit in een terminal.
- Op de computer waarop je Machine draait, opent `assistant open` je dashboard zonder Tailscale. Bij een eerste installatie wordt het dashboard aan het einde voor je geopend. Die browser blijft 30 dagen ingelogd nadat je hem voor het laatst hebt gebruikt. Met `assistant open --sign-out` log je uit. Dit is nog niet getest op een Mac of Windows.
- Controleer alles met `assistant doctor`. De opdracht geeft voor elk probleem een oplossing.
- De nieuwste ondertekende release wordt geïnstalleerd. Daarna werkt je Machine zichzelf elke nacht bij, alleen met ondertekende releases en wanneer er niets actief is. Op Linux en Windows gebeurt dit met een systeemtimer, op een Mac met een achtergrondtaak. Een Mac die de hele nacht in de sluimerstand stond, wordt bijgewerkt zodra hij weer actief wordt. Als een update mislukt of je Machine al een week niet is bijgewerkt, verschijnt er een to-do. Wil je liever handmatig bijwerken? Stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel je Machine aan je account, dan opent de telefoonapp hem zodra je inlogt. De installer biedt dit aan het einde aan. Later kun je `assistant pair` uitvoeren. Maak dit ongedaan met `assistant unpair`.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
