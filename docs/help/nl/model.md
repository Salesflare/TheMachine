---
title: Model
area: settings
summary: Welk AI-model je werk doet, hoeveel denkwerk het gebruikt en hoeveel van je abonnementslimiet al op is.
covers: settings:model, chat-model
code: dashboard.html, docs/models.md, chat_model.py, models.py
order: 5
translated: add3e117906dbbbe
---
In **Instellingen** > **Model** zie je welke AI-modellen je werk doen en hoe je bent ingelogd, bijvoorbeeld met ChatGPT. Bij elk model staat waarvoor het wordt gebruikt: **Lezen en to-do's**, **Concepten** of **Lezen, to-do's en concepten** als één model alles doet.

## Inbegrepen AI of je eigen model

Als je gehoste account dit aanbiedt, kun je bij **AI** kiezen tussen **Inbegrepen** en **Je eigen**. Je kunt altijd weer wisselen. Voor Inbegrepen hoef je niet in te loggen. Het gebruikt kleinere modellen die geschikt zijn voor dagelijks gebruik: voor concepten wordt GPT-6.1 Terra gebruikt, voor al het andere GPT-6 Luna. Je eigen model gebruikt de krachtigere modellen van je abonnement. Als Inbegrepen actief is, laat een balk zien hoeveel van deze maand al is verbruikt en wanneer de limiet wordt gereset.

Met Inbegrepen worden minder to-do's vooraf opgesteld. Zo blijft het gebruik binnen de maandlimiet.

**Je eigen** gebruikt je login voor ChatGPT, Claude of een andere AI. Met **Je eigen model koppelen** open je Je AI in je account, waar je kunt inloggen. Totdat je een eigen model koppelt, blijft Inbegrepen werken. Als het gebruik voor deze maand op is, verschijnt ook **Je eigen model koppelen**. Schakel je over op Inbegrepen nadat je eigen abonnementslimiet is bereikt, dan kan het werk meteen doorgaan: de limieten van je abonnement gelden niet voor Inbegrepen.

Je eigen model neemt het pas over als het een testbericht beantwoordt. Lukt dat niet, dan blijft Inbegrepen werken en zie je bij **AI** waarom, bijvoorbeeld ‘Je AI reageerde niet op tijd.’ of ‘Je AI heeft de gebruikslimiet bereikt.’ Met **Opnieuw proberen** probeer je je eigen model nog eens.

Als een gehoste Machine geen werkende AI heeft, bijvoorbeeld omdat het inloggen bij ChatGPT of Claude niet is afgerond, staat dat onder **Wacht op jou**. Met **Opnieuw inloggen** open je Je AI. Met **Inbegrepen AI gebruiken** kan het werk met één druk op de knop doorgaan.

Op een gehoste Machine met een ChatGPT-login is GPT-6.2 Sol het hoofdmodel. Het antwoordt sneller dan GPT-6.1 Sol voor dezelfde prijs.

Als The Machine je ChatGPT-login zelf vernieuwt, staat dat bij het model: **Ingelogd gehouden door The Machine**. De login wordt op tijd vernieuwd, op een rustig moment en nooit terwijl er iets draait. Staat er dat het vernieuwen niet actief is of steeds mislukt, dan werkt je login nog wel en krijgt het team een melding. Als ChatGPT je uitlogt, zie je dat onder **Wacht op jou**.

Op een gehoste Machine blijft een Claude-login ongeveer een jaar geldig. Met `claude auth login` verloopt die ongeveer vier weken nadat je bent ingelogd. Drie dagen van tevoren zie je dit onder **Wacht op jou** en krijg je een e-mail. Als de login is verlopen, krijg je één melding en, als die nog niet is verstuurd, ook die e-mail. Tot je weer inlogt, staat werk op de achtergrond stil. Met **Opnieuw inloggen** los je dit in één stap op en wordt het werk meteen hervat.

Bij een persoonlijk ChatGPT- of Claude-abonnement kan standaard worden ingesteld dat je chats worden gebruikt om modellen te trainen. Met **Training met je gegevens uitschakelen** open je die instelling bij de aanbieder. Met **Gedaan** verberg je de melding.

## Model en denkwerk voor chats

Kies onder **Chats** het model en het niveau van het denkwerk voor je to-do-chats en Hulp. Je ziet alleen de modellen en niveaus die bij je login beschikbaar zijn.

Meer denkwerk levert betere antwoorden op moeilijke vragen op, maar duurt langer en verbruikt meer van je abonnement. **Ultra denkwerk** schakelt hulpmodellen in voor de moeilijkste vragen en verbruikt het meest. Een nieuwe Machine begint met **Weinig denkwerk**: goede resultaten voor veel minder van je abonnement. Een wijziging geldt vanaf je volgende bericht.

Wil je dit alleen voor één chat wijzigen? Tik dan onder het berichtenveld op het model of niveau van het denkwerk. Kies opnieuw de optie uit Instellingen om de instelling van Instellingen te volgen.

Controles, je profiel en concepten die vooraf worden opgesteld, gebruiken hun eigen model.

## Limieten

Als je abonnement gebruikslimieten heeft, zoals de limieten van 5 uur en per week bij een ChatGPT- of Claude-abonnement, zie je hoeveel je hebt gebruikt en wanneer elke limiet wordt gereset. Alleen kijken verbruikt niets van je abonnement.

## Ruimte voor je eigen chats

Werk op de achtergrond laat ruimte over voor je eigen chats. Het pauzeert bij ongeveer 65% van de limiet van 5 uur. Controles van nieuwe berichten gaan door tot ongeveer 90% van de weeklimiet. Ander werk gebruikt ongeveer een zevende van de week per dag. Een login zonder limieten, zoals een API-sleutel, pauzeert nooit.

Werk op de achtergrond draait nooit op GPT-6 Astra. Met een ChatGPT-login en OpenClaw ouder dan 2026.11.10 gebruikt het GPT-6.1 Sol, ook als je hoofdmodel GPT-6.2 Sol is. GPT-6.2 gebruikt daar de instructies uit de cache niet opnieuw, waardoor het meer van je abonnement verbruikt. Vanaf OpenClaw 2026.11.10 gebruikt werk op de achtergrond weer je hoofdmodel. Voor je chats blijft het model dat je hebt gekozen gelden.

Voordat een controle begint, haalt een klein model (GPT-6 Luna met ChatGPT, Haiku met Claude) nieuwsbrieven, aanbiedingen en appmeldingen eruit die duidelijk geen actie nodig hebben. Zo verbruiken controles minder van je abonnement. Deze berichten blijven doorzoekbaar. Berichten van mensen, rekeningen, beveiligingswaarschuwingen en inlogcodes worden altijd gecontroleerd.

## Voordat een limiet is bereikt

Als je ChatGPT-abonnement nog resets heeft, verschijnt er bij To-do's een korte melding zodra werk op de achtergrond langzamer gaat: bij ongeveer 65% van de limiet van 5 uur of 90% van de weeklimiet. Je ziet hoeveel je hebt gebruikt en hoeveel resets je nog hebt. Met **Een reset gebruiken** zet je de limieten weer op nul nadat je dit hebt bevestigd. Met × verberg je de melding totdat de limiet wordt gereset. Zonder resets verschijnt er geen melding.

Op een gehoste Machine ziet en gebruikt je Machine resets zodra Codex op je Machine is ingelogd met hetzelfde ChatGPT-account. Tot die tijd zie je bij To-do's en Instellingen **Resets inschakelen**. Hiermee open je de Codex-stap op je installatiepagina. Daar log je in met een code, net als bij je ChatGPT-login.

## Wanneer een limiet is bereikt

Bovenaan het dashboard staat welke limiet is bereikt en wanneer die wordt gereset. Werk wacht en gaat daarna verder waar het was gebleven. Er gaat niets verloren. Heeft je ChatGPT-abonnement resets, dan zet **Een reset gebruiken** de limieten weer op nul. Op een gehoste Machine waarop Codex niet is ingelogd, opent **Resets inschakelen** in plaats daarvan je installatiepagina. Anders opent **Resets bekijken in ChatGPT** de pagina van ChatGPT.

Als de limiet is bereikt voordat je voor het eerst kijkt, staat dat bij To-do's. Zodra de limiet wordt gereset, begint de eerste controle vanzelf. Heeft het account van een API-sleutel geen tegoed meer, voeg dan tegoed toe bij je aanbieder. De eerste controle begint dan binnen enkele minuten vanzelf. Een API-sleutel zonder uitleesbare gebruikslimieten, zoals een gratis Gemini-sleutel, telt als beperkt als de aanbieder verzoeken blijft weigeren. Werk wacht dan telkens een halfuur voordat het opnieuw wordt geprobeerd.

Een gehoste Machine met Inbegrepen AI vraagt je het volgende zodra de limiet is bereikt: ‘Je ChatGPT-limiet is bereikt. Doorgaan met Inbegrepen AI totdat de limiet wordt gereset?’ Met **Inbegrepen AI gebruiken** kan je werk meteen doorgaan. Dezelfde melding staat bij de AI-stap op je installatiepagina.

Je eigen model blijft je hoofdmodel. Inbegrepen AI neemt het alleen over zolang de limiet geldt. Bovenaan het dashboard staat bijvoorbeeld: ‘Inbegrepen AI wordt gebruikt totdat je ChatGPT-limiet om 18:30 wordt gereset.’ Daarna neemt je eigen model vanzelf weer over. Als het gebruik van Inbegrepen voor deze maand op is, wordt het werk weer gepauzeerd zoals hiervoor.

Als Inbegrepen AI je hoofdmodel is en het maandelijkse gebruik op is, wacht het werk tot de nieuwe maand. Bovenaan het dashboard staat dat, bijvoorbeeld: ‘De gebruikslimiet van Inbegrepen AI is bereikt. Wordt op 1 jan. gereset.’ Schakel onder **Instellingen** > **Model** over op je eigen model om eerder verder te gaan.

## Met een terugvalmodel

Als je Machine een terugvalmodel heeft bij een ander abonnement of een andere aanbieder, neemt dat model het over zodra een limiet is bereikt. Er hoeft dan niets te wachten. Bovenaan het dashboard staat bijvoorbeeld: ‘ChatGPT-limiet bereikt, terugvalmodel wordt gebruikt.’ Als het terugvalmodel niet meer werkt, worden de pauzes weer hervat.

## Het hoofdmodel wijzigen

Het hoofdmodel wordt voor de rest van The Machine gebruikt. Wijzig het op een gehoste Machine op je installatiepagina onder Je AI, of via **Login wijzigen** onder **AI**. Gebruik je je eigen computer? Bekijk dan [ChatGPT](chatgpt.md), [Mistral](mistral.md) en de [gids voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).
