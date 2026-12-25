---
title: Mistral
area: connections
summary: Gebruik je Machine met de modellen van Mistral via een API-sleutel van Mistral. Le Chat Pro bevat API-tegoed.
covers: mistral
code: docs/models.md, dashboard/settings-models.js
site: Other AI services, Save key, Keys, Remove
translated: 5535b38238c8c890
---
## Waarvoor het bedoeld is

Mistral is een Europese AI-aanbieder. Met een API-sleutel van Mistral leest en schrijft je Machine concepten met de modellen van Mistral. We trainen geen AI-modellen: verzoeken gaan rechtstreeks naar Mistral, onder jouw account en volgens hun voorwaarden. Kies je in plaats daarvan voor Included AI, dan draait die op Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt.

## Een sleutel aanmaken

Mistral biedt geen login voor andere apps, dus hiervoor heb je een API-sleutel nodig. Open in de [Mistral-console](https://console.mistral.ai/) API keys en maak een sleutel aan. Le Chat Pro bevat maandelijks API-tegoed. Is dat op, dan brengt Mistral kosten per gebruik in rekening.

## Koppelen

Open op een gehoste Machine je installatiepagina, ga naar Jouw AI en open **Andere AI-diensten**. Kies Mistral als provider, plak de sleutel en druk op **Sleutel opslaan**. De sleutel wordt eerst bij Mistral gecontroleerd. Daarna test je Machine hem met één heel klein verzoek. Als de sleutel niet klopt, zie je dat meteen en wordt er niets opgeslagen.

Mistral Large wordt het hoofdmodel. Mistral Small is ook beschikbaar als goedkopere optie voor chats of als terugvaloptie.

Gebruik op je eigen computer de [handleiding voor modellen](https://github.com/Salesflare/TheMachine/blob/main/docs/models.md).

## Gebruik

Bij **Instellingen** en **Model** staat ‘Gebruikt je Mistral API-sleutel’. Een API-sleutel heeft geen gebruikslimieten, dus werk op de achtergrond wordt hierdoor nooit onderbroken. Zie [Model](model.md).

## Verwijderen

Ga op je installatiepagina naar Jouw AI en druk onder **Sleutels** naast Mistral op **Verwijderen**. De sleutel wordt van je Machine verwijderd. Als Mistral je hoofdmodel was, neemt een ander gekoppeld model het over. Wil je de sleutel zelf intrekken, verwijder hem dan in de Mistral-console. Tot die tijd blijft hij werken. Ook oudere versleutelde back-ups van je Machine kunnen de sleutel bevatten totdat ze verlopen.
