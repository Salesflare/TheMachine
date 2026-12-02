---
title: Hulp vragen
area: troubleshooting
summary: Meld een bug vanaf je dashboard, schrijf ons of geef ons team een dag toegang tot je Machine.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: 7b7407ccd97daf31
---
## Schrijf ons

Mail naar support@themachine.computer. Je krijgt antwoord van een echt persoon.

Bij een gehoste Machine staat onderaan het dashboard **Gaat er iets mis?**. Daarmee open je het formulier **Een probleem melden** voor je account.

## Een bug melden

Open **Help** en kies **Een bug melden**. Ook in een foutmelding staat een knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg zo nodig een screenshot toe: **Screenshot maken** van het dashboard of **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** ingeschakeld als dat kan. Het voegt versies, controles en recente fouten toe, maar geen berichten, sleutels of adressen. Ook kan ons team 24 uur lang de logboeken en instellingen van je Machine bekijken. Lees meer over [toegang voor support](get-support.md#support-access). Als je het vinkje weghaalt, worden alleen je tekst en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt vanzelf verstuurd.

Daarna nemen wij het over. Een zelfgehoste Machine kan een melding versturen als hij verbonden is met het Network. Zo niet, schrijf ons dan.

Je kunt ook in de chat aan je Machine vertellen dat er iets mis is. Hij opent dan **Een bug melden** voor je, met jouw tekst en een korte samenvatting ingevuld. Er wordt niets verstuurd totdat je op **Versturen** tikt.

Zodra we een bug die je hebt gemeld oplossen en je Machine de oplossing uitvoert, laten we je dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelfgehoste Machine krijgt dit bericht zodra hij verbonden is met het Network.

In de melding staat de vraag of alles nu echt werkt. Tik op **Werkt nu** of op **Nog niet goed** om te vertellen wat nog niet klopt. Je kunt ook een afbeelding toevoegen. Je reactie wordt een nieuwe melding voor ons, gekoppeld aan de eerste. Met **×** sluit je de melding zonder antwoord.

Geen verbinding, of meerdere meldingen achter elkaar verstuurd? Je melding gaat niet verloren. Je Machine bewaart hem en verstuurt hem later vanzelf. Tot die tijd staat hij onder **Wacht op verzending**.

## Toegang voor support

Ons team kan je helpen door je Machine te bekijken, maar alleen als je dat toestaat. Als je een bug meldt met **Supportrapport meesturen** ingeschakeld, wordt de toegang geactiveerd zodra je op **Versturen** drukt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logboeken, instellingen, versies, hoe elke verbinding synchroniseert en recente fouten, opgeschoond zoals in het supportrapport. Nooit je berichten, sleutels, wachtwoorden of de namen van je contacten.
- De toegang wordt pas ingeschakeld nadat je account dit bevestigt en wordt meteen uitgeschakeld op je Machine. Na 24 uur verloopt hij vanzelf. Zolang de toegang actief is, zie je dat onder **Instellingen**, **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat ons team meekijkt, wordt dat met het tijdstip vermeld onder **Instellingen**, **Activiteit**. Lees meer over [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Dit slaat een bestand op met versies, de controles van `assistant doctor`, recente logboeken en je instellingen, maar zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Gaat het om een bug in de opensource-app? Meld die dan via [GitHub](https://github.com/Salesflare/TheMachine/issues) en gebruik alleen verzonnen gegevens.
