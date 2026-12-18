---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine op je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a56db07b587304f6
---
## Waarvoor het is

Log in met ChatGPT. Je Machine leest ermee en maakt concepten, op je eigen ChatGPT-abonnement. We trainen geen AI-modellen: aanvragen gaan rechtstreeks naar OpenAI, onder je account en de voorwaarden van OpenAI.

## Inloggen

Klik op **Inloggen met ChatGPT** op je installatiepagina als je een gehoste Machine gebruikt. Later uitgelogd? Klik op **ChatGPT opnieuw koppelen**.

**Stap 1.** Open [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Zet onderaan "Inloggen met een apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word" aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan gebruik je een werkabonnement. Zie hieronder.

**Stap 2.** Klik op **Code kopiëren en OpenAI openen** en plak de code daar. Gebruik je liever geen ChatGPT? Klik op **Iets anders gebruiken**.

Duurt het langer dan ongeveer een minuut? Controleer de schakelaar opnieuw in [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Klik op **Nieuwe code**.

Als de pagina **Inbegrepen AI gebruiken** aanbiedt, klik daar dan op om zonder login aan de slag te gaan. Inbegrepen AI draait op Microsoft Azure OpenAI in de EU. Het codevenster blijft open onder **Ook ChatGPT koppelen**: keur de code goed en ChatGPT neemt het over. Als de code verloopt, blijft Inbegrepen AI werken en kun je een nieuwe code aanvragen.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de werkruimte of leden met een code kunnen inloggen. Tot dat is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de beheerder van je werkruimte en verloopt de code op je installatiepagina.

De eigenaar of beheerder van de werkruimte schakelt dit in ChatGPT in:

1. Open [Instellingen voor de werkruimte, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar "Codex lokaal" (in sommige werkruimtes "Codex en Work lokaal").
3. Schakel "Leden toestaan Codex lokaal te gebruiken" (of "Leden toestaan Codex en Work lokaal te gebruiken") en "Apparaatcodeverificatie voor Codex CLI inschakelen" in.

Voer daarna de code in, of klik op **Nieuwe code** als die is verlopen. Ben je geen beheerder? Stuur deze stappen door. In de tussentijd kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als die optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. Bij **Instellingen**, **Model** zie je hoeveel van elke limiet je hebt gebruikt en wanneer die wordt gereset. Werk op de achtergrond wordt ruim vóór een limiet gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Klik bij **Leren**, **Skills** op **Importeren**, kies **Van ChatGPT** en klik op **Zoek mijn skills**. Alleen de instructies ervan worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina (of log op je eigen computer op dezelfde manier in bij een andere aanbieder). Wil je de toegang aan de kant van OpenAI intrekken? Log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
