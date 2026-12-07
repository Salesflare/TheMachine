---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine met je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## Waarvoor het is

Log in met ChatGPT en je Machine leest en maakt concepten met ChatGPT, via je eigen ChatGPT-abonnement. The Machine heeft geen eigen AI: aanvragen gaan rechtstreeks naar OpenAI, onder je account en hun voorwaarden.

## Inloggen

Druk op **Inloggen met ChatGPT** op je installatiepagina en voer de code die daar staat in bij ChatGPT. Later uitgelogd? Druk op **Opnieuw inloggen bij ChatGPT**.

Is de code verlopen voordat je hem invoerde, of is het inloggen vastgelopen? Bij de AI-stap kun je **Inbegrepen AI gebruiken** zonder in te loggen, of **Opnieuw proberen** voor een nieuwe code.

Weigert OpenAI de code? Open je [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security), scrol naar beneden en schakel "Inloggen met apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word" in. Voer de code daarna opnieuw in.

Zie je die schakelaar niet? Dan heb je een werkabonnement. Lees hieronder verder.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Totdat dit is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

Een eigenaar of beheerder van de werkruimte kan dit inschakelen in ChatGPT:

1. Open [Werkruimte-instellingen, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar "Codex Local" (in sommige werkruimten heet dit "Codex and Work Local").
3. Schakel "Leden toestaan Codex lokaal te gebruiken" (of "Leden toestaan Codex en Work lokaal te gebruiken") en "Apparaatcodeverificatie voor Codex CLI inschakelen" in.

Druk daarna op **Nieuwe code aanvragen** op je installatiepagina. Ben je geen beheerder? Stuur deze stappen door. Druk intussen onder de code op **Inbegrepen AI gebruiken** (of op **Inbegrepen AI gebruiken** zodra de code is verlopen) om aan de slag te gaan zonder in te loggen. Je kunt later overstappen op ChatGPT.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een weeklimiet. Bij **Instellingen** > **Model** zie je hoeveel je van elke limiet hebt gebruikt en wanneer die wordt gereset. Werk op de achtergrond wordt ruim voor het bereiken van een limiet gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Zodra een limiet is bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Ga naar **Instellingen** > **Skills**, druk op **Importeren**, kies **Van ChatGPT** en druk op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina (of log op je eigen computer op dezelfde manier in bij een andere provider). Wil je de toegang ook bij OpenAI intrekken, log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
