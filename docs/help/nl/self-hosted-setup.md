---
title: Draai The Machine op je eigen computer
area: getting-started
summary: Installeer de open-source-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 67902cc4744eeaa7
---
Gebruik The Machine gratis op je eigen computer. De app is open source (AGPL) en je gegevens blijven van jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de open-source-agent waarop The Machine draait. De installer kan OpenClaw voor je installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen 25.
- Tailscale om je dashboard vanaf je telefoon te openen.
- Een normaal gebruikersaccount, geen rootaccount.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft ingesteld. Daarna wordt `./install.sh` uitgevoerd.

Ben je daar al ingelogd bij Claude Code met een betaald Claude-abonnement? De installer vraagt of je Machine dat mag gebruiken. Zo hoef je niet opnieuw in te loggen bij een model.

De installer zoekt je accounts, koppelt ze een voor een en toont een voorbeeld van de afgelopen week voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je e-mail: druk bovenaan **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Zonder account staat **Je eigen app gebruiken** er direct onder.
- Druk daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je e-mail en agenda worden tegelijk gekoppeld.
- Andere bronnen: ga naar **Koppelingen** en kies daarna het type bron. Gebruik je je eigen Google-client of Entra-app? Voer dan `assistant connect` uit in een terminal.
- Op de computer waarop je Machine draait, opent `assistant open` je dashboard zonder Tailscale. Je blijft in die browser ingelogd tot 30 dagen na je laatste gebruik. Met `assistant open --sign-out` log je uit. Dit is nog niet getest op een Mac of Windows.
- Controleer alles met `assistant doctor`. Voor elk probleem wordt een oplossing weergegeven.
- De nieuwste ondertekende release wordt geïnstalleerd. De app werkt zichzelf elke nacht bij, maar alleen met ondertekende releases en als er niets draait. Op Linux en Windows gebeurt dit met een systeemtimer, op een Mac met een achtergrondtaak. Als je Mac de hele nacht in de sluimerstand stond, wordt de app bijgewerkt zodra hij weer actief is. Als een update mislukt of je Machine al een week niet is bijgewerkt, verschijnt er een to-do. Liever zelf bijwerken? Stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel je Machine aan je account. Nadat je bent ingelogd, opent de telefoonapp hem. De installer biedt dit aan het einde aan. Je kunt het later ook doen met `assistant pair`. Maak het ongedaan met `assistant unpair`.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
