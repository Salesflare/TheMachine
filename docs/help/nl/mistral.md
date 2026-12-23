---
title: Mistral
area: connections
summary: Gebruik Mistral-modellen op je Machine met een API-sleutel van Mistral. Le Chat Pro bevat API-tegoed.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 0479f4cb460cb2a1
---
## Waarvoor het is

Mistral is een Europese AI-aanbieder. Met een API-sleutel van Mistral leest je Machine berichten en maakt hij concepten met de modellen van Mistral. We trainen geen AI-modellen: aanvragen gaan rechtstreeks naar Mistral, onder je account en volgens hun voorwaarden. Kies je in plaats daarvan voor Inbegrepen AI, dan draait die op Microsoft Azure OpenAI. Aanvragen kunnen ook buiten de EU worden verwerkt.

## Een sleutel aanvragen

Mistral biedt geen login voor andere apps, dus je hebt een API-sleutel nodig. Open de [Mistral-console](https://console.mistral.ai/), ga naar API-sleutels en maak er een aan. Le Chat Pro bevat maandelijks API-tegoed. Daarna brengt Mistral kosten per gebruik in rekening.

## Koppelen

Open op een gehoste Machine je installatiepagina, ga naar Je AI en open **Andere AI-services**. Kies Mistral als provider, plak de sleutel en druk op **Sleutel opslaan**. De sleutel wordt eerst gecontroleerd bij Mistral. Daarna test je Machine hem met één klein verzoek. Als de sleutel onjuist is, zie je dat meteen en wordt er niets opgeslagen.

Mistral Large wordt het hoofdmodel. Mistral Small is ook beschikbaar als goedkopere optie voor chats of als reserve.

Gebruik je je eigen computer? Bekijk dan de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Gebruik

Bij **Instellingen** > **Model** staat ‘Gebruikt je Mistral API-sleutel’. Een API-sleutel heeft geen gebruikslimieten, dus taken op de achtergrond worden er nooit door onderbroken. Zie [Model](model.md).

## Verwijderen

Ga op je installatiepagina naar Je AI en druk onder **Sleutels** naast Mistral op **Verwijderen**. De sleutel wordt van je Machine verwijderd. Als Mistral je hoofdmodel was, neemt een ander gekoppeld model het over. Wil je de sleutel zelf intrekken, verwijder hem dan in de Mistral-console.
