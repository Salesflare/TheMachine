---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine met je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## Waarvoor je het gebruikt

Log in met ChatGPT. Je Machine leest en schrijft dan met ChatGPT, via je eigen ChatGPT-abonnement. We trainen geen AI-modellen: verzoeken gaan rechtstreeks naar OpenAI, onder jouw account en volgens hun voorwaarden.

## Inloggen

Klik op een gehoste Machine op **Inloggen met ChatGPT** op je installatiepagina.

Later uitgelogd? Klik bovenaan bij To-do's of in de e-mail of het Telegram-bericht hierover op **Opnieuw inloggen**. Alles gebeurt in één venster: klik op **Code kopiëren en OpenAI openen**, plak de code daar en ga terug. Je Machine stelt ChatGPT dan een korte vraag en laat weten of het werkt. Is de code verlopen? Klik op **Nieuwe code aanvragen**. Je oude login blijft actief totdat de nieuwe is goedgekeurd.

Heb je voor de inbegrepen AI gekozen? Dan blijft die het werk doen. Klik op **Je ChatGPT gebruiken** om over te stappen.

De eerste keer:

**Stap 1.** Open de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Zet onderaan ‘Inloggen met een apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word’ aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan heb je een werkabonnement. Zie hieronder.

**Stap 2.** Klik op **Code kopiëren en OpenAI openen** en plak de code daar. Weigert OpenAI de code later? Bij **Weigert OpenAI de code?** staan dezelfde schakelaars. Gebruik je liever geen ChatGPT? Klik op **Iets anders gebruiken**.

Wacht je na ongeveer een minuut nog steeds? Controleer de schakelaar opnieuw in de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Klik op **Nieuwe code**.

Biedt de pagina **Inbegrepen AI gebruiken** aan? Klik erop om zonder login aan de slag te gaan. Inbegrepen AI draait op Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt. De code blijft beschikbaar onder **ChatGPT ook koppelen**. Keur de code goed en ChatGPT neemt het over. Verloopt de code, dan blijft Inbegrepen AI werken en kun je een nieuwe code aanvragen.

Klik op je eigen computer onder **Instellingen** en **Model** op **Doorgaan met ChatGPT**. Werkt je Machine daar met OpenClaw? Voer dan `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de workspace of leden kunnen inloggen met een code. Totdat dat is toegestaan, vraagt de pagina van OpenAI je om contact op te nemen met de workspacebeheerder en verloopt de code op je installatiepagina.

Een workspace-eigenaar of -beheerder schakelt dit in ChatGPT als volgt in:

1. Open [Workspace-instellingen, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar ‘Codex Local’ (in sommige workspaces heet dit ‘Codex and Work Local’).
3. Zet ‘Leden toestaan Codex lokaal te gebruiken’ (of ‘Leden toestaan Codex en Work lokaal te gebruiken’) en ‘Apparaatcodeverificatie voor Codex CLI inschakelen’ aan.

Voer daarna de code in, of klik op **Nieuwe code** als die is verlopen. Ben je geen beheerder? Stuur deze stappen naar de beheerder. In de tussentijd kun je met **Inbegrepen AI gebruiken** aan de slag zonder login, als die optie op je installatiepagina staat.

## Gebruikslimieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een wekelijkse limiet. Bij **Instellingen** en **Model** zie je hoeveel je van beide hebt gebruikt en wanneer de limieten worden gereset. Achtergrondtaken worden ruim voordat een limiet is bereikt gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Zie [Model](model.md).

## Je ChatGPT-skills importeren

Klik bij **Leren** en **Skills** op **Importeren**, kies **Van ChatGPT** en klik op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Zie [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina. Gebruik je je eigen computer, log dan op dezelfde manier in bij een andere provider. Wil je de toegang aan de kant van OpenAI intrekken? Log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
