---
title: Gebruik The Machine op je eigen computer
area: getting-started
summary: Installeer de open-source-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: c2db05cfc26b8067
---
Gebruik The Machine gratis op je eigen computer. De app is open source (AGPL) en je gegevens blijven van jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder terminal.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de open-source-agent waarop The Machine draait. De installer biedt aan om die te installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, geen 25.
- Tailscale om je dashboard vanaf je telefoon te openen.
- Een gewoon gebruikersaccount, geen rootaccount.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Hiermee wordt WSL2 met Ubuntu en alles wat de app nodig heeft ingesteld. Daarna wordt `./install.sh` uitgevoerd.

De installer vindt je accounts, koppelt ze één voor één en laat een voorbeeld van afgelopen week zien voordat er iets wordt ingeschakeld.

## Na de installatie

- Koppel je mail: klik bovenaan bij **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Heb je geen account? **Je eigen app gebruiken** staat er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Mail en agenda worden samen gekoppeld.
- Andere bronnen: **Koppelingen** en daarna het type bron. Je eigen Google-client of Entra-app: voer in een terminal `assistant connect` uit.
- Controleer alles met `assistant doctor`. Voor elk probleem wordt een oplossing weergegeven.
- De nieuwste ondertekende release wordt geïnstalleerd. Updates worden ook als ondertekende releases uitgebracht.
- Koppel hem aan je account. Nadat je inlogt, opent de telefoonapp hem. Ontkoppelen verwijdert die koppeling.

De volledige handleiding staat in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
