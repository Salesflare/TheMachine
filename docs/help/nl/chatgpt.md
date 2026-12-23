---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine met je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## Waarvoor het bedoeld is

Log in met ChatGPT en je Machine leest en schrijft concepten met ChatGPT, via je eigen ChatGPT-abonnement. We trainen geen AI-modellen: aanvragen gaan rechtstreeks naar OpenAI, onder je account en de voorwaarden van OpenAI.

## Inloggen

Druk op een gehoste Machine op **Inloggen met ChatGPT** op je installatiepagina. Later uitgelogd? Druk op **ChatGPT opnieuw koppelen**.

**Stap 1.** Open [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Schakel onderaan 'Inloggen met een apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word' in. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan gebruik je een werkabonnement. Zie hieronder.

**Stap 2.** Druk op **Code kopiëren en OpenAI openen** en plak de code daar. Gebruik je liever geen ChatGPT? Druk op **Iets anders gebruiken**.

Duurt het na ongeveer een minuut nog steeds? Controleer de schakelaar opnieuw in [de beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Druk op **Nieuwe code**.

Als de pagina **Inbegrepen AI gebruiken** aanbiedt, druk je daarop om zonder in te loggen aan de slag te gaan. Inbegrepen AI draait op Microsoft Azure OpenAI. Aanvragen kunnen ook buiten de EU worden verwerkt. De code blijft beschikbaar onder **ChatGPT ook koppelen**: keur de code goed en ChatGPT neemt het over. Is de code verlopen? Inbegrepen AI blijft werken en je kunt een nieuwe code aanvragen.

Voer op je eigen computer `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de workspace of leden met een code kunnen inloggen. Zolang dat niet is toegestaan, vraagt de pagina van OpenAI je contact op te nemen met de workspacebeheerder en verloopt de code op je installatiepagina.

Een workspace-eigenaar of -beheerder schakelt dit in bij ChatGPT:

1. Open [Workspace-instellingen, machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek 'Codex Local' (in sommige workspaces heet dit 'Codex and Work Local').
3. Schakel 'Leden toestaan Codex lokaal te gebruiken' (of 'Leden toestaan Codex en Work lokaal te gebruiken') en 'Apparaatcodeverificatie voor Codex CLI inschakelen' in.

Voer daarna de code in, of druk op **Nieuwe code** als die is verlopen. Ben je geen beheerder? Stuur deze stappen door. Ondertussen kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als die optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. Bij **Instellingen** en **Model** zie je hoeveel je van beide hebt gebruikt en wanneer de limieten worden gereset. Werk op de achtergrond wordt ruim vóór het bereiken van een limiet gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als je een limiet bereikt, staat bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Druk bij **Leren** en **Skills** op **Importeren**, kies **Van ChatGPT** en druk op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina. Gebruik je je eigen computer? Log dan op dezelfde manier in bij een andere provider. Trek de toegang aan de kant van OpenAI in door de sessie af te melden in je beveiligingsinstellingen van ChatGPT.
