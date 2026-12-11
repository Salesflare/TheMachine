---
title: Salesflare CRM
area: connections
summary: Je accounts, contactpersonen en deals, zodat je Machine weet wie belangrijk is. Hij leest ze met je API-sleutel.
covers: connector:salesflare
code: assistant.py, onboarding.py
site: More sources, Connect, Remove
translated: 364dc0cd354a00f2
---
## Wat hij leest

Je accounts, contactpersonen en deals in Salesflare, plus de feed van elk account: e-mails van collega's waarbij je niet betrokken was en meetings met notities.

In de [Inbox](inbox.md) staat een e-mailgesprek uit Salesflare onder de naam van de klant en zie je het onderwerp, net als in Gmail. Open het gesprek om te lezen wat er is verstuurd. Als de nieuwste e-mail heeft geleid tot een to-do die als gedaan of niet nodig is gemarkeerd, blijft de link in de bijbehorende rij staan. To-do's die worden afgesloten als **Lijkt gedaan**, blijven buiten de rij in de Inbox.

E-mails behouden hun alinea-indeling en enkele regeleinden, met een lege regel tussen de handtekening en het geciteerde bericht eronder. Oudere e-mails krijgen hun indeling terug zodra ze via een reguliere synchronisatie binnenkomen.

## Wat hij kan aanpassen

Niets. (Op je eigen computer kan de instelling `join_pipelines` ervoor zorgen dat je wordt toegevoegd aan accounts in geselecteerde pipelines. Deze instelling staat standaard uit.)

## Koppelen

1. Open in Salesflare [Instellingen, API-sleutels](https://app.salesflare.com/#/settings/apikeys) en maak een sleutel aan.
2. Op een gehoste Machine: open je installatiepagina op app.themachine.computer/setup, ga naar **Meer bronnen**, open Salesflare CRM, plak de sleutel en klik op **Koppelen**.
3. In het dashboard: **Koppelingen**, **Klanten**, Salesflare CRM. Plak de sleutel en klik op **Koppelen**. Op de kaart zie je vervolgens hoever de synchronisatie is.

## Synchronisatiegegevens

Onder **Koppelingen**, **Klanten** zie je bij Salesflare hoever de synchronisatie is: hoeveel accounts deze ronde zijn gecontroleerd, hoeveel er zijn overgeslagen omdat Salesflare te traag was en hoeveel je API-sleutel niet kan openen (**geen toegang**). Als een ronde uren duurt, krijg je de melding dat die mogelijk is vastgelopen.

De tegels tonen hoeveel accounts hij deze week heeft gelezen en hoeveel e-mails en meetings hij heeft opgehaald.

Als je geen toegang hebt tot een paar accounts, hoef je niets te doen: de rest wordt gewoon opgehaald. Als je API-sleutel helemaal geen accounts kan openen, staat er op de kaart **Heeft je hulp nodig**. Gebruik dan de sleutel van een gebruiker die er wel toegang toe heeft. Met een nieuwe sleutel begint de synchronisatie opnieuw en worden de gegevens van de afgelopen week weer gelezen. Als Salesflare steeds een time-out geeft, maar het bij elke nieuwe poging wel lukt, staat er dat Salesflare **soms traag is**.

Als Salesflare feedtoegang voor API-sleutels voor je team niet heeft ingeschakeld, staat dat op de kaart. Er komen dan geen e-mails of meetings binnen totdat Salesflare-support dit inschakelt. De toegang wordt de eerste dag elke 10 minuten opnieuw gecontroleerd en daarna ongeveer elk uur. Zodra het werkt, gaat de synchronisatie vanzelf verder.

- **Stoppen**: er komen geen nieuwe gegevens binnen totdat je op **Start** klikt. De synchronisatie gaat verder waar die was gebleven.
- **Sync herstarten**: begint opnieuw en leest de gegevens van de afgelopen week weer in. Er gaat niets verloren van wat al is opgehaald.
- **API-sleutels**: opent de pagina met API-sleutels van Salesflare, waar je een nieuwe sleutel kunt maken.

## Ontkoppelen

- In het dashboard: **Koppelingen**, open Salesflare, **Details** en daarna **Ontkoppelen**. Wat al is opgehaald, blijft staan.
- Op een gehoste Machine kun je ook op **Verwijderen** naast Salesflare klikken op je installatiepagina.

## De API-sleutel intrekken in Salesflare

Verwijder de API-sleutel in Salesflare via Instellingen, API-sleutels.
