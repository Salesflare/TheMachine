---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine op je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 93a2ee5fe628f599
---
## Waarvoor dit dient

Log in met ChatGPT en je Machine gebruikt het om te lezen en concepten te schrijven, via je eigen ChatGPT-abonnement. We trainen geen AI-modellen: verzoeken gaan rechtstreeks naar OpenAI, via je account en volgens hun voorwaarden.

## Inloggen

Klik op een gehoste Machine op **Inloggen met ChatGPT** op je installatiepagina. Later uitgelogd? Klik dan op **ChatGPT opnieuw koppelen**.

**Stap 1.** Open de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Zet onderaan 'Inloggen met een apparaatcode voor Codex, Excel, PowerPoint en Word inschakelen' aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan gebruik je een werkabonnement: lees hieronder verder.

**Stap 2.** Klik op **Code kopiëren en OpenAI openen** en plak de code daar. Gebruik je liever geen ChatGPT? Klik dan op **Iets anders gebruiken**.

Duurt het langer dan ongeveer een minuut? Controleer de instelling opnieuw bij de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Klik dan op **Nieuwe code**.

Biedt de pagina **Inbegrepen AI gebruiken** aan? Klik daarop om aan de slag te gaan zonder in te loggen. Inbegrepen AI werkt via Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt. De code blijft beschikbaar onder **Ook ChatGPT koppelen**: keur hem goed en ChatGPT neemt het over. Blijft de code verlopen, dan blijft Inbegrepen AI werken en kun je een nieuwe code aanvragen.

Klik op je eigen computer onder **Instellingen**, **Model** op **Doorgaan met ChatGPT**. Werkt je Machine daar met OpenClaw? Voer dan `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Zolang dit niet is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

De eigenaar of beheerder van de werkruimte schakelt dit in ChatGPT in:

1. Open [Werkruimte-instellingen, machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar 'Codex Local' (in sommige werkruimten 'Codex and Work Local').
3. Schakel 'Leden toestaan Codex lokaal te gebruiken' (of 'Leden toestaan Codex en Work lokaal te gebruiken') en 'Verificatie met een apparaatcode voor Codex CLI inschakelen' in.

Voer daarna de code in of klik op **Nieuwe code** als deze is verlopen. Geen beheerder? Stuur deze stappen dan door. In de tussentijd kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als die optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. Bij **Instellingen**, **Model** zie je hoeveel je van beide hebt verbruikt en wanneer de limieten worden gereset. Werk op de achtergrond wordt ruim voordat een limiet is bereikt gepauzeerd, zodat er genoeg ruimte overblijft voor je eigen chats. Zodra je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Klik bij **Leren**, **Skills** op **Importeren**, kies **Van ChatGPT** en klik op **Zoek mijn skills**. Alleen de instructies van je skills worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina (of log op je eigen computer op dezelfde manier in bij een andere aanbieder). Wil je de toegang ook bij OpenAI intrekken? Log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
