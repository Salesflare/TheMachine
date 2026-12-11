---
title: Salesflare CRM
area: connections
summary: Accounts, contactpersonen en deals, zodat hij weet wie belangrijk is. Hij leest mee met je API-sleutel.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: ebad7aa388906369
---
## Wat hij leest

Je accounts, contactpersonen en deals in Salesflare, en de feed van elk account: e-mails van collega's waar je niet bij stond en meetings met notities.

In de [Inbox](inbox.md) staat een e-mailgesprek uit Salesflare onder de naam van de klant. Je ziet het onderwerp, net als in Gmail. Open het gesprek om te lezen wat er is verstuurd.

## Wat hij kan aanpassen

Niets. (Op je eigen computer kan de instelling `join_pipelines` ervoor zorgen dat hij je toevoegt aan accounts in de gekozen pipelines. Deze instelling staat standaard uit.)

## Koppelen

1. Open in Salesflare [Instellingen, API-sleutels](https://app.salesflare.com/#/settings/apikeys) en maak een sleutel aan.
2. Op een gehoste Machine: open je installatiepagina op app.themachine.computer/setup, ga naar **Meer bronnen**, open Salesflare CRM, plak de sleutel en druk op **Koppelen**.
3. In het dashboard: **Koppelingen**, **Klanten**, Salesflare CRM. Plak de sleutel en druk op **Koppelen**. Op de kaart zie je daarna hoe ver hij is.

## Syncgegevens

Onder **Koppelingen**, **Klanten** zie je bij Salesflare hoe ver hij is: hoeveel accounts deze ronde zijn gecontroleerd, hoeveel er zijn overgeslagen omdat Salesflare te traag was en hoeveel niet toegankelijk zijn met je API-sleutel (**geen toegang**). Als een ronde uren duurt, kan hij vastgelopen zijn.

De tegels tellen de accounts die hij deze week heeft gelezen en de e-mails en meetings die hij heeft binnengehaald.

Een paar accounts waar je geen toegang toe hebt, hoef je niet op te lossen: de rest komt gewoon binnen. Als je API-sleutel geen enkel account kan openen, staat er op de kaart **Heeft je hulp nodig**. Gebruik dan de sleutel van een gebruiker die de accounts wel kan zien. Met een nieuwe sleutel begint hij opnieuw en leest hij de afgelopen week weer in. Als Salesflare steeds een time-out geeft, maar het bij elke nieuwe poging wel lukt, staat er dat Salesflare **soms traag is**.

Als Salesflare feedtoegang voor API-sleutels voor je team niet heeft ingeschakeld, staat dat op de kaart. Er komen dan geen e-mails of meetings binnen totdat Salesflare-support de toegang inschakelt. De eerste dag controleert hij dit elke 10 minuten, daarna ongeveer elk uur. Zodra het werkt, gaat hij vanzelf verder.

- **Stoppen**: er komt niets nieuws binnen totdat je op **Starten** drukt. Hij gaat verder vanaf het punt waar hij was.
- **Sync herstarten**: begint opnieuw en leest de afgelopen week weer in. Alles wat hij al heeft binnengehaald, blijft behouden.
- **API-sleutels**: opent de pagina met API-sleutels van Salesflare, waar je een nieuwe sleutel kunt maken.

## Loskoppelen

- In het dashboard: open onder **Koppelingen** Salesflare, kies **Details** en daarna **Ontkoppelen**. Alles wat hij al heeft binnengehaald, blijft behouden.
- Op een gehoste Machine kun je ook naast Salesflare op je installatiepagina op **Verwijderen** drukken.

## De toegang in Salesflare intrekken

Verwijder de API-sleutel in Salesflare, onder Instellingen, API-sleutels.
