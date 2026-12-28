---
title: ChatGPT
area: connections
summary: Log in met ChatGPT om je Machine met je ChatGPT-abonnement te gebruiken en je ChatGPT-skills te importeren.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: f2f2781293fd906b
---
## Waarvoor je het gebruikt

Log in met ChatGPT. Je Machine leest en schrijft dan concepten met ChatGPT, via je eigen ChatGPT-abonnement. We trainen geen AI-modellen: aanvragen gaan rechtstreeks naar OpenAI, onder jouw account en volgens hun voorwaarden.

## Inloggen

Druk op je gehoste Machine op **Inloggen met ChatGPT** op je installatiepagina.

Later uitgelogd? Druk bovenaan bij To-do's of in de e-mail of het Telegram-bericht daarover op **Opnieuw inloggen**. Alles gebeurt in één venster: druk op **Code kopiëren en OpenAI openen**, plak de code daar en ga terug. Je Machine stelt ChatGPT dan een korte vraag en laat weten of het werkt. Is de code verlopen? Druk op **Nieuwe code aanvragen**. Je oude login blijft actief totdat de nieuwe is goedgekeurd.

Vraagt een kaart bovenaan bij To-do's je om op **Inloggen met ChatGPT** te drukken? Voor deze manier heb je geen code nodig. In de app van The Machine bevestig je dit op de ChatGPT-pagina en keer je terug. In een browser kom je op een pagina terecht die niet opent. Kopieer het adres, keer terug en druk op **Plak het adres**. Hiervoor heb je een betaald abonnement nodig.

Als je Inbegrepen AI hebt gekozen, blijft die het werk doen. Druk op **ChatGPT gebruiken** om over te schakelen.

De eerste keer:

**Stap 1.** Open de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Zet onderaan **‘Inloggen met een apparaatcode inschakelen voor Codex, Excel, PowerPoint en Word’** aan. Staat dit al aan? Ga dan naar stap 2. Zie je deze optie niet? Dan gebruik je een werkabonnement. Zie hieronder.

**Stap 2.** Druk op **Code kopiëren en OpenAI openen** en plak de code daar. Weigert OpenAI de code later? **Weigert OpenAI de code?** bevat dezelfde opties. Gebruik je liever geen ChatGPT? Druk op **Iets anders gebruiken**.

Wacht je na ongeveer een minuut nog steeds? Controleer de optie opnieuw in de [beveiligingsinstellingen van ChatGPT](https://chatgpt.com/settings/security). Is de code verlopen? Druk op **Nieuwe code aanvragen**.

Biedt de pagina **Inbegrepen AI gebruiken** aan? Druk erop om zonder login te beginnen. Inbegrepen AI draait op Microsoft Azure OpenAI. Aanvragen kunnen ook buiten de EU worden verwerkt. De code blijft beschikbaar onder **Ook ChatGPT koppelen**: keur hem goed, dan neemt ChatGPT het over. Verloopt de code, dan blijft Inbegrepen AI werken en kun je een nieuwe code aanvragen.

Druk op je eigen computer onder **Instellingen**, **Model** op **Doorgaan met ChatGPT**. Werkt je Machine daar met OpenClaw? Voer dan `openclaw models auth login` uit in een terminal.

## Werkabonnementen

Bij ChatGPT Business, Enterprise of Edu bepaalt de workspace of leden kunnen inloggen met een code. Tot die optie is ingeschakeld, vraagt de pagina van OpenAI je contact op te nemen met de workspacebeheerder en verloopt de code op je installatiepagina.

Een eigenaar of beheerder van de workspace schakelt de optie in ChatGPT in:

1. Open [Workspace-instellingen, Machtigingen en rollen](https://chatgpt.com/admin/permissions).
2. Zoek naar **‘Codex lokaal’** (in sommige workspaces **‘Codex en Work lokaal’**).
3. Schakel **‘Leden toestaan Codex lokaal te gebruiken’** (of **‘Leden toestaan Codex en Work lokaal te gebruiken’**) en **‘Apparaatcodeverificatie voor Codex CLI inschakelen’** in.

Voer daarna de code in of druk op **Nieuwe code aanvragen** als die is verlopen. Ben je geen beheerder? Stuur deze stappen dan naar de beheerder. In de tussentijd kun je met **Inbegrepen AI gebruiken** aan de slag zonder in te loggen, als die optie op je installatiepagina staat.

## Gebruiks limieten

Een ChatGPT-abonnement heeft een limiet van 5 uur en een weeklimiet. Onder **Instellingen**, **Model** zie je hoeveel je van elke limiet hebt gebruikt en wanneer die wordt gereset. Achtergrondtaken worden ruim voordat een limiet is bereikt gepauzeerd, zodat er ruimte overblijft voor je eigen chats. Als je een limiet bereikt, zie je bovenaan het dashboard wanneer die wordt gereset. Bekijk [Model](model.md).

## Je ChatGPT-skills importeren

Druk onder **Leren**, **Skills** op **Importeren**, kies **Van ChatGPT** en druk op **Zoek mijn skills**. Alleen de instructies worden geïmporteerd. Bekijk [Skills](skills.md).

## Verwijderen

Kies een ander model op je installatiepagina. Op je eigen computer kun je ook op dezelfde manier inloggen bij een andere provider. Wil je de toegang aan de kant van OpenAI intrekken? Log dan uit bij de sessie in je beveiligingsinstellingen van ChatGPT.
