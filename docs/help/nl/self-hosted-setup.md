---
title: Gebruik The Machine op je eigen computer
area: getting-started
summary: Installeer de open source-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: b9507da14e67c408
---
Gebruik The Machine gratis op je eigen computer. De app is open source (AGPL) en je gegevens blijven bij jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder terminal.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de open source-agent waarop The Machine draait. De installer biedt aan om die te installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen versie 25.
- Tailscale om je dashboard vanaf je telefoon te openen.
- Een normaal gebruikersaccount, geen root.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Dit installeert WSL2 met Ubuntu en alles wat de app nodig heeft. Daarna wordt `./install.sh` uitgevoerd.

De installer vindt je accounts, koppelt ze één voor één en toont een voorbeeld van vorige week voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je mail: klik bovenaan bij **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om je account te koppelen. Zonder account staat **Je eigen app gebruiken** er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je mail en agenda worden tegelijk gekoppeld.
- Andere bronnen: **Koppelingen** en daarna het type van de bron. Gebruik je je eigen Google-client of Entra-app? Voer dan `assistant connect` uit in een terminal.
- Controleer alles met `assistant doctor`. De opdracht geeft voor elk probleem een oplossing.
- De nieuwste ondertekende versie wordt geïnstalleerd. De app werkt zichzelf elke nacht bij, maar alleen met ondertekende versies en als er niets draait. Op Linux en Windows gebeurt dat met een systeemtimer. Op een Mac gebeurt het op de achtergrond. Als je Mac de hele nacht in de sluimerstand staat, wordt de app bijgewerkt zodra hij weer actief is. Mislukt een update, of is je Machine al een week niet bijgewerkt, dan krijg je daar een to-do over. Wil je liever zelf bijwerken? Stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel je Machine aan je account. Nadat je bent ingelogd, opent de telefoonapp je Machine. De installer biedt dit aan het einde aan. Je kunt het later ook doen met `assistant pair`. Als je de koppeling verbreekt, wordt die link verwijderd.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
