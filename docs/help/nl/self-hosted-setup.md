---
title: Gebruik The Machine op je eigen computer
area: getting-started
summary: Installeer de opensource-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 990ede6740a05957
---
Gebruik The Machine gratis op je eigen computer. De app is opensource (AGPL) en je gegevens blijven bij jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan gewoon zonder.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de opensource-agent waarop The Machine draait. De installer biedt aan om OpenClaw te installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen versie 25.
- Tailscale, om je dashboard vanaf je telefoon te openen.
- Een gewone gebruikersaccount, geen root-account.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft ingesteld, waarna `./install.sh` wordt uitgevoerd.

Ben je daar al ingelogd bij Claude Code en heb je een betaald Claude-abonnement? De installer vraagt of je Machine Claude Code mag gebruiken. Zo hoef je niet opnieuw in te loggen bij een model.

De installer zoekt je accounts, koppelt ze één voor één en laat een voorbeeld van de afgelopen week zien voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je e-mail: klik bovenaan bij **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Heb je geen account, dan staat **Je eigen app gebruiken** er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je e-mail en agenda worden tegelijk gekoppeld.
- Heb je het voorbeeld overgeslagen, dan begint je Machine met de eerste analyse zodra je AI een korte test doorstaat en de eerste e-mail binnen is. Bij **To-do's** zie je de voortgang en daarna wat hij heeft gelezen.
- Andere bronnen: **Koppelingen** en daarna het type bron. Je eigen Google-client of Entra-app instellen: `assistant connect` in een terminal.
- Open op de computer waarop je Machine draait `assistant open` om je dashboard zonder Tailscale te openen. Na de eerste installatie wordt het dashboard aan het einde automatisch geopend. Je blijft in die browser ingelogd tot 30 dagen na je laatste gebruik. Met `assistant open --sign-out` log je uit. Dit is nog niet getest op een Mac of Windows.
- Controleer alles met `assistant doctor`. Je krijgt voor elk probleem een oplossing.
- De nieuwste ondertekende versie wordt geïnstalleerd. De app werkt zichzelf elke nacht bij, maar alleen met ondertekende versies en als er niets actief is. Op Linux en Windows gebeurt dat met een systeemtimer, op een Mac met een achtergrondtaak. Als een Mac de hele nacht in de slaapstand stond, wordt de app bijgewerkt zodra hij weer actief wordt. Als een update mislukt of je Machine al een week niet is bijgewerkt, verschijnt er een to-do. Wil je liever handmatig bijwerken, stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel hem aan je account en de telefoonapp opent hem zodra je inlogt. De installer biedt dit aan het einde aan. Je kunt later ook `assistant pair` uitvoeren. Maak dit ongedaan met `assistant unpair`.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
