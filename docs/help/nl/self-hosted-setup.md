---
title: Gebruik The Machine op je eigen computer
area: getting-started
summary: Installeer de opensource-app op Linux, macOS of Windows. Gratis, met je eigen model en je eigen gegevens.
covers: self-hosted
code: install.sh, install.ps1, docs/getting-started.md
order: 2
translated: 967e37b77aedb893
---
Gebruik The Machine gratis op je eigen computer. De app is opensource (AGPL) en je gegevens blijven bij jou. Voor de installatie heb je een terminal nodig. Je accounts koppelen kan zonder.

## Wat je nodig hebt

- OpenClaw 2026.11.10 of nieuwer, de opensource-agent waar The Machine op draait. De installer kan die voor je installeren.
- Python 3.12 of nieuwer en Node.js 24 (24.22.1 of nieuwer) of 26.12.1 of nieuwer, niet 25.
- Tailscale, om het dashboard vanaf je telefoon te openen.
- Een normaal gebruikersaccount, geen root-account.

## Installeren

Op Linux of macOS (macOS is in bèta):

1. `git clone https://github.com/Salesflare/TheMachine.git ~/.openclaw/workspace/tools/personal-assistant`
2. `cd ~/.openclaw/workspace/tools/personal-assistant && ./install.sh`

Op Windows (bèta) draait de app in WSL2. Voer in PowerShell `irm https://raw.githubusercontent.com/Salesflare/TheMachine/main/install.ps1 | iex` uit. Dit installeert WSL2 met Ubuntu en alles wat de app nodig heeft, en voert daarna `./install.sh` uit.

De installer vindt je accounts, koppelt ze een voor een en toont een voorbeeld van de afgelopen week voordat er iets wordt ingeschakeld.

## Na de installatie

- Je e-mail koppelen: klik bovenaan **To-do's** op **Gmail** (of **Outlook**) en daarna op **Koppel deze Machine** om hem aan je account te koppelen. Heb je geen account, dan staat **Je eigen app gebruiken** er direct onder.
- Klik daarna op **Inloggen met Google** (of **Inloggen met Microsoft** voor Outlook). Je e-mail en agenda worden tegelijk gekoppeld.
- Andere bronnen: **Koppelingen** en daarna het type bron. Gebruik je je eigen Google-client of Entra-app? Voer dan `assistant connect` uit in een terminal.
- Controleer alles met `assistant doctor`. Voor elk probleem wordt een oplossing getoond.
- De nieuwste ondertekende release wordt geïnstalleerd. De app werkt zichzelf elke nacht bij, alleen met ondertekende releases en wanneer er niets actief is. Op Linux en Windows gebeurt dit met een systeemtimer, op een Mac met een achtergrondtaak. Als een Mac de hele nacht in de sluimerstand stond, wordt de app bijgewerkt zodra hij weer actief is. Mislukt een update, of is je Machine al een week niet bijgewerkt, dan krijg je een to-do. Wil je liever handmatig bijwerken? Stel dan `"auto_update": false` in config.json in en voer `./install.sh` opnieuw uit.
- Koppel je Machine aan je account. De telefoonapp opent hem zodra je bent ingelogd. Als je de koppeling ongedaan maakt, wordt die verbinding verwijderd.

Je vindt de volledige handleiding in de repository: [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md).
