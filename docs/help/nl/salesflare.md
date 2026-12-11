---
title: Salesflare CRM
area: connections
summary: Accounts, contacten en deals, zodat hij weet wie belangrijk is. Hij leest ze met je API-sleutel.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 901dec186142b216
---
## Wat hij leest

Je accounts, contacten en deals in Salesflare, en de feed van elk account: e-mails van collega's waar je zelf niet bij betrokken was, en meetings met notities.

In de [Inbox](inbox.md) staat een e-mailgesprek uit Salesflare onder de naam van de klant. Je ziet het onderwerp, net als in Gmail. Open het gesprek om te lezen wat er is verstuurd. Als de laatste e-mail leidde tot een to-do die als Gedaan of Niet nodig is gemarkeerd, blijft de link in de rij staan. To-do's met de status **Lijkt gedaan** blijven buiten de rij in de Inbox.

## Wat hij kan aanpassen

Niets. (Op je eigen computer kan de instelling `join_pipelines` ervoor zorgen dat hij je toevoegt aan accounts in geselecteerde pipelines. Deze instelling staat standaard uit.)

## Koppelen

1. Open in Salesflare [Instellingen, API-sleutels](https://app.salesflare.com/#/settings/apikeys) en maak een sleutel aan.
2. Op een gehoste Machine: open je installatiepagina op app.themachine.computer/setup, ga naar **Meer bronnen**, open Salesflare CRM, plak de sleutel en klik op **Koppelen**.
3. Ga in het dashboard naar **Koppelingen**, **Klanten**, Salesflare CRM, plak de sleutel en klik op **Koppelen**. Op de kaart zie je daarna de voortgang.

## Synchronisatiedetails

Onder **Koppelingen**, **Klanten** zie je bij Salesflare de voortgang: hoeveel accounts deze ronde zijn gecontroleerd, hoeveel er zijn overgeslagen omdat Salesflare te traag was en hoeveel accounts niet toegankelijk zijn met je API-sleutel (**geen toegang**). Als een ronde uren duurt, kan die vastgelopen zijn.

Op de tegels zie je hoeveel accounts hij deze week heeft gelezen en hoeveel e-mails en meetings hij heeft binnengehaald.

Een paar accounts waar je geen toegang toe hebt, zijn geen probleem: de rest wordt gewoon opgehaald. Als je API-sleutel helemaal geen accounts kan openen, meldt de kaart **Heeft je hulp nodig**. Gebruik dan de sleutel van een gebruiker die wel toegang heeft. Met een nieuwe sleutel begint de synchronisatie opnieuw en worden de gegevens van de afgelopen week opnieuw gelezen. Als Salesflare steeds een time-out geeft, maar het bij elke nieuwe poging wel lukt, meldt de kaart dat Salesflare **soms traag** is.

Als Salesflare feedtoegang voor API-sleutels voor je team nog niet heeft ingeschakeld, meldt de kaart dat. Er worden dan geen e-mails of meetings opgehaald totdat de supportafdeling van Salesflare dit inschakelt. De toegang wordt de eerste dag elke 10 minuten opnieuw gecontroleerd, daarna ongeveer elk uur. Zodra het werkt, gaat de synchronisatie vanzelf verder.

- **Stoppen**: er wordt niets nieuws opgehaald totdat je op **Starten** klikt. De synchronisatie gaat verder waar die was gebleven.
- **Sync herstarten**: begint opnieuw en leest de gegevens van de afgelopen week opnieuw. Er gaat niets verloren van wat al is opgehaald.
- **API-sleutels**: opent de pagina met API-sleutels van Salesflare, waar je een nieuwe sleutel kunt maken.

## Ontkoppelen

- Ga in het dashboard naar **Koppelingen**, open Salesflare, klik op **Details** en daarna op **Ontkoppelen**. De gegevens die al zijn opgehaald, blijven bewaard.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Salesflare klikken op je installatiepagina.

## Toegang intrekken in Salesflare

Verwijder de API-sleutel in Salesflare, onder Instellingen, API-sleutels.
