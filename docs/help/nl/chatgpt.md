---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine op je ChatGPT-abonnement te laten draaien en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## Waarvoor het bedoeld is

Log in met ChatGPT. Je Machine leest en schrijft concepten met ChatGPT, op je eigen ChatGPT-abonnement. The Machine heeft geen eigen AI: verzoeken gaan rechtstreeks naar OpenAI, via je account en onder hun voorwaarden.

## Inloggen

Gebruik je een gehoste Machine? Druk dan op **Inloggen met ChatGPT** op je installatiepagina. Later uitgelogd? Druk op **ChatGPT opnieuw koppelen**.

**Stap 1.** Open [ChatGPT-beveiligingsinstellingen](https://chatgpt.com/settings/security). Zet onderaan 'Inloggen met een apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word' aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan gebruik je een werkabonnement. Bekijk het gedeelte hieronder.

**Stap 2.** Druk op **Kopieer code en open OpenAI** en plak de code daar. Liever geen ChatGPT? Druk op **Iets anders gebruiken**.

Duurt het nog steeds langer dan ongeveer een minuut? Controleer de schakelaar opnieuw in [ChatGPT-beveiligingsinstellingen](https://chatgpt.com/settings/security). Is de code verlopen? Druk op **Nieuwe code**.

Biedt de pagina **Inbegrepen AI gebruiken** aan? Druk erop om zonder in te loggen aan de slag te gaan. De code blijft beschikbaar onder **Ook ChatGPT koppelen**: keur hem goed en ChatGPT neemt het over. Verloopt de code, dan blijft Inbegrepen AI actief en kun je een nieuwe code aanvragen.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden kunnen inloggen met een code. Tot dit is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

De eigenaar of beheerder van een werkruimte schakelt dit in bij ChatGPT:

1. Open [Instellingen van de werkruimte, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek 'Codex lokaal' (in sommige werkruimten 'Codex en Work lokaal').
3. Schakel 'Leden toestaan Codex lokaal te gebruiken' (of 'Leden toestaan Codex en Work lokaal te gebruiken') en 'Apparaatcodeverificatie voor Codex CLI inschakelen' in.

Voer daarna de code in of druk op **Nieuwe code** als deze is verlopen. Ben je geen beheerder? Stuur deze stappen naar de beheerder. Ondertussen kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als die optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. In **Instellingen** bij **Model** zie je hoeveel van beide limieten je hebt gebruikt en wanneer ze worden gereset. Werk op de achtergrond wordt ruim vóór een limiet gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Zodra een limiet is bereikt, staat bovenaan het dashboard wanneer deze wordt gereset. Bekijk [Model](model.md).

## Je ChatGPT-skills importeren

Druk in **Instellingen** bij **Skills** op **Importeren**, kies **Van ChatGPT** en druk op **Zoek mijn skills**. Alleen de instructies van je skills worden geïmporteerd. Bekijk [Skills](skills.md).

## ChatGPT verwijderen

Kies een ander model op je installatiepagina. Op je eigen computer kun je ook op dezelfde manier inloggen bij een andere provider. Trek de toegang in bij OpenAI door uit te loggen bij de sessie in je ChatGPT-beveiligingsinstellingen.
