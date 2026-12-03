---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine op je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI
translated: 91ad22266718bf77
---
## Waarvoor het is

Log in met ChatGPT. Je Machine leest en maakt concepten met ChatGPT, op je eigen ChatGPT-abonnement. The Machine heeft geen eigen AI: verzoeken gaan rechtstreeks naar OpenAI, onder jouw account en de voorwaarden van OpenAI.

## Inloggen

Klik op je gehoste Machine op **Inloggen met ChatGPT** op je installatiepagina en voer de code die daar staat in bij ChatGPT. Later uitgelogd? Klik op **ChatGPT opnieuw koppelen**.

Wijst OpenAI de code af? Open je [ChatGPT-beveiligingsinstellingen](https://chatgpt.com/settings/security), scrol helemaal naar beneden en zet de schakelaar 'Inloggen met apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word' aan. Voer de code daarna opnieuw in.

Zie je die schakelaar niet? Dan gebruik je een werkabonnement. Zie hieronder.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Totdat dat is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

Een eigenaar of beheerder van de werkruimte schakelt dit in ChatGPT in:

1. Open [Instellingen van de werkruimte, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar 'Codex Local' (in sommige werkruimten 'Codex and Work Local').
3. Zet 'Leden toestaan Codex lokaal te gebruiken' (of 'Leden toestaan Codex en Work lokaal te gebruiken') en 'Apparaatcodeverificatie inschakelen voor Codex CLI' aan.

Klik daarna op **Een nieuwe code aanvragen** op je installatiepagina. Ben je geen beheerder? Stuur deze stappen door. Klik ondertussen op **Ingebouwde AI gebruiken** in dezelfde stap om aan de slag te gaan zonder in te loggen. Je kunt later overstappen op ChatGPT.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een weeklimiet. Onder **Instellingen** > **Model** zie je hoeveel je van beide hebt verbruikt en wanneer de limieten worden gereset. Achtergrondtaken worden ruim voordat een limiet is bereikt gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als een limiet is bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Ga naar **Instellingen** > **Skills**, klik op **Importeren**, kies **Van ChatGPT** en klik op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina (of log op je eigen computer op dezelfde manier in bij een andere provider). Trek de toegang aan de kant van OpenAI in door de sessie af te melden in je ChatGPT-beveiligingsinstellingen.
