---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine met je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Use Included AI, Use Included AI instead
translated: e2543466fdd11104
---
## Waarvoor is het bedoeld?

Log in met ChatGPT en je Machine leest en schrijft concepten met ChatGPT, via je eigen ChatGPT-abonnement. The Machine heeft zelf geen AI: verzoeken gaan rechtstreeks naar OpenAI, onder jouw account en hun voorwaarden.

## Inloggen

Druk op je installatiepagina op **Inloggen met ChatGPT** als je een gehoste Machine gebruikt. Voer daarna de code die je ziet in op ChatGPT. Ben je later uitgelogd? Druk dan op **ChatGPT opnieuw koppelen**.

Wijst OpenAI de code af? Open je [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security), scrol naar beneden en zet de schakelaar ‘Inloggen met apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word’ aan. Voer de code daarna opnieuw in.

Zie je die schakelaar niet? Dan gebruik je een werkabonnement. Lees hieronder verder.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Zolang dat niet is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

Een eigenaar of beheerder van de werkruimte schakelt dit in bij ChatGPT:

1. Open [Werkruimte-instellingen, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar ‘Codex Local’ (in sommige werkruimten ‘Codex and Work Local’).
3. Schakel ‘Leden toestaan Codex lokaal te gebruiken’ (of ‘Leden toestaan Codex en Work lokaal te gebruiken’) en ‘Apparaatcodeverificatie voor Codex CLI inschakelen’ in.

Druk daarna op je installatiepagina op **Nieuwe code aanvragen**. Ben je geen beheerder? Stuur deze stappen door. Druk in de tussentijd onder de code op **Inbegrepen AI gebruiken** (of op **Inbegrepen AI gebruiken** zodra de code is verlopen) om aan de slag te gaan zonder in te loggen. Je kunt later overstappen op ChatGPT.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. Onder **Instellingen** > **Model** zie je hoeveel van elke limiet je hebt gebruikt en wanneer die wordt gereset. Werk op de achtergrond wordt ruim voordat je een limiet bereikt gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Lees meer over [Model](model.md).

## Je ChatGPT-skills importeren

Druk onder **Instellingen** > **Skills** op **Importeren**, kies **Van ChatGPT** en druk op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Lees meer over [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina (of log op je eigen computer op dezelfde manier in bij een andere provider). Wil je de toegang intrekken aan de kant van OpenAI? Log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
