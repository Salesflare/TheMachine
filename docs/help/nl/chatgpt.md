---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine op je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f4047f1564407303
---
## Waarvoor is dit?

Log in met ChatGPT en je Machine leest en schrijft concepten met ChatGPT, op je eigen ChatGPT-abonnement. We trainen geen AI-modellen: verzoeken gaan rechtstreeks naar OpenAI, onder jouw account en volgens hun voorwaarden.

## Inloggen

Gebruik je een gehoste Machine? Klik dan op **Inloggen met ChatGPT** op je installatiepagina. Later uitgelogd? Klik op **ChatGPT opnieuw koppelen**.

**Stap 1.** Open [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Zet onderaan "Enable device code sign-in for Codex, Excel, PowerPoint, and Word" aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan heb je een werkabonnement. Zie hieronder.

**Stap 2.** Klik op **Code kopiëren en OpenAI openen** en plak de code daar. Gebruik je liever geen ChatGPT? Klik op **Iets anders gebruiken**.

Wacht je na ongeveer een minuut nog steeds? Controleer de schakelaar opnieuw in [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Klik dan op **Nieuwe code**.

Biedt de pagina **Inbegrepen AI gebruiken** aan? Klik erop om aan de slag te gaan zonder in te loggen. Inbegrepen AI draait op Microsoft Azure OpenAI in de EU. De code blijft beschikbaar onder **Ook ChatGPT koppelen**: keur hem goed en ChatGPT neemt het over. Verloopt de code, dan blijft Inbegrepen AI werken en kun je een nieuwe code aanvragen.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Tot dit is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

Een eigenaar of beheerder van de werkruimte schakelt dit in ChatGPT in:

1. Open [Workspace settings, Permissions & roles](https://chatgpt.com/admin/permissions).
2. Zoek naar "Codex Local" (in sommige werkruimtes "Codex and Work Local").
3. Zet "Allow members to use Codex locally" (of "Allow members to use Codex and Work Locally") en "Enable device code authentication for Codex CLI" aan.

Voer daarna de code in of klik op **Nieuwe code** als die is verlopen. Ben je geen beheerder? Stuur deze stappen naar de beheerder. In de tussentijd kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als deze optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een weeklimiet. Onder **Instellingen** en **Model** zie je hoeveel van elke limiet je hebt gebruikt en wanneer die wordt gereset. Achtergrondwerk wordt ruim voordat je een limiet bereikt gepauzeerd, zodat je ruimte overhoudt voor je eigen chats. Zodra je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Ga naar **Instellingen** > **Skills**, klik op **Importeren**, kies **Van ChatGPT** en klik op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina. Op je eigen computer kun je op dezelfde manier inloggen bij een andere provider. Trek de toegang aan de kant van OpenAI in door uit te loggen bij de sessie in de beveiligingsinstellingen van ChatGPT.
