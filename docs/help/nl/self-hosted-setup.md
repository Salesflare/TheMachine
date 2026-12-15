---
title: Gebruik The Machine op je eigen computer
area: getting-started
summary: Installeer de opensource-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: bc683adafc7f2551
---
Gebruik The Machine gratis op je eigen computer. De app is open source (AGPL) en je gegevens blijven bij jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de opensource-agent waarop The Machine draait. Het installatieprogramma biedt aan om OpenClaw te installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen versie 25.
- Tailscale, om het dashboard vanaf je telefoon te openen.
- Een normaal gebruikersaccount, geen root-account.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft ingesteld. Daarna wordt `./install.sh` uitgevoerd.

Ben je daar al ingelogd bij Claude Code met een betaald Claude-abonnement? Dan vraagt het installatieprogramma of je Machine dat abonnement mag gebruiken. Je hoeft dan niet opnieuw in te loggen bij een model.

Het installatieprogramma vindt je accounts, koppelt ze een voor een en toont een voorbeeld van vorige week voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je e-mail: klik bovenaan **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om die aan je account te koppelen. Heb je geen account, dan staat **Je eigen app gebruiken** er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je e-mail en agenda worden tegelijk gekoppeld.
- Andere bronnen: **Koppelingen** en daarna het type bron. Voor je eigen Google-client of Entra-app: voer `assistant connect` uit in een terminal.
- Op de computer waarop je Machine draait, opent `assistant open` je dashboard zonder Tailscale. Na een eerste installatie wordt het dashboard aan het einde automatisch geopend. Je blijft in die browser ingelogd tot 30 dagen na je laatste gebruik. Met `assistant open --sign-out` word je uitgelogd. Dit is nog niet getest op een Mac of Windows.
- Controleer alles met `assistant doctor`. Voor elk probleem krijg je een oplossing.
- De nieuwste ondertekende release wordt geïnstalleerd. De app werkt zichzelf elke nacht bij, alleen met ondertekende releases en als er niets actief is. Op Linux en Windows gebeurt dat met een systeemtimer, op een Mac met een achtergrondtaak. Als een Mac de hele nacht in de sluimerstand stond, wordt de app bijgewerkt zodra hij weer actief wordt. Mislukt een update of is je Machine al een week niet bijgewerkt, dan verschijnt er een to-do. Wil je liever zelf bijwerken, stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel de app aan je account en na het inloggen opent de telefoonapp je Machine. Het installatieprogramma biedt dit aan het einde aan. Je kunt het later ook doen met `assistant pair`. Maak de koppeling ongedaan met `assistant unpair`.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
