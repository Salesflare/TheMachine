---
title: Mistral
area: connections
summary: Gebruik de modellen van Mistral voor je Machine met een API-sleutel van Mistral. Le Chat Pro bevat API-tegoed.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 6b4229375288ec7f
---
## Waarvoor het is

Mistral is een Europese AI-aanbieder. Met een API-sleutel van Mistral leest je Machine teksten en maakt hij concepten met de modellen van Mistral. Je Machine heeft zelf geen AI: verzoeken gaan rechtstreeks naar Mistral, via je account en volgens hun voorwaarden.

## Een sleutel aanmaken

Mistral biedt geen login voor andere apps, dus je hebt een API-sleutel nodig. Open API-sleutels in de [Mistral-console](https://console.mistral.ai/) en maak er een aan. Le Chat Pro bevat maandelijks API-tegoed. Daarna brengt Mistral kosten per gebruik in rekening.

## Koppelen

Open op een gehoste Machine je installatiepagina, ga naar Je AI en open **Andere AI-services**. Kies Mistral als provider, plak de sleutel en druk op **Sleutel opslaan**. De sleutel wordt eerst bij Mistral gecontroleerd en je Machine test hem met één heel klein verzoek. Als de sleutel niet klopt, zie je dat meteen en wordt er niets opgeslagen.

Mistral Large wordt het hoofdmodel. Mistral Small is ook beschikbaar, als goedkopere optie voor chats of als terugvaloptie.

Raadpleeg op je eigen computer de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Gebruik

Bij **Instellingen** > **Model** staat 'Gebruikt je API-sleutel van Mistral'. Een API-sleutel heeft geen gebruikslimiet, dus achtergrondtaken worden hierdoor nooit onderbroken. Zie [Model](model.md).

## Verwijderen

Druk op je installatiepagina onder Je AI bij **Sleutels** naast Mistral op **Verwijderen**. De sleutel wordt van je Machine verwijderd. Als Mistral je hoofdmodel was, neemt een ander gekoppeld model het over. Wil je de sleutel zelf intrekken, verwijder die dan in de Mistral-console.
