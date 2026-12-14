---
title: Hulp vragen
area: troubleshooting
summary: Meld een bug via je dashboard, mail ons of laat ons team een dag meekijken op je Machine.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
site: Report a problem
order: 9
translated: f1bd4eb2de1b8794
---
## Mail ons

Mail naar support@themachine.computer. Een medewerker antwoordt.

Bij een gehoste Machine staat onderaan het dashboard ‘Er gaat iets mis?’. Daarmee open je het formulier **Een probleem melden** van je account.

## Een bug melden

Open **Help** en kies **Een bug melden**. Bij een foutmelding staat ook een knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg zo nodig een screenshot toe: maak een **Screenshot maken** van het dashboard of kies **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** aangevinkt als dat kan. Het voegt versies, controles en recente fouten toe, maar geen berichten, sleutels of adressen. Ook kan ons team dan 24 uur lang de logboeken en instellingen van je Machine bekijken. Lees meer bij [Toegang voor support](get-support.md#support-access). Als je het vinkje weghaalt, worden alleen je beschrijving en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt vanzelf nagestuurd.

Daarna nemen wij het over. Een zelfgehoste Machine kan een bugrapport versturen zodra hij op het Network zit. Lukt dat niet, mail ons dan.

Je kunt je Machine ook gewoon in de chat vertellen dat er iets mis is. Hij opent dan **Een bug melden** en vult je eigen woorden en een korte samenvatting in. Er wordt niets verstuurd totdat je op **Versturen** tikt.

Zodra we een bug hebben opgelost die je hebt gemeld en je Machine de oplossing uitvoert, laten we je dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelfgehoste Machine krijgt dit bericht zodra hij op het Network zit. De e-mail komt zodra de versie met de oplossing beschikbaar is. Daarin staat hoe je meteen kunt updaten en of je Machine vannacht zelf wordt bijgewerkt. De melding op het dashboard verschijnt zodra je Machine de oplossing uitvoert.

De melding vraagt of het nu echt werkt. Tik op **Werkt nu**, of op **Nog niet goed** om te vertellen wat er nog mis is. Voeg zo nodig een afbeelding toe. Je reactie wordt een nieuw rapport voor ons, gekoppeld aan het eerste. Met **×** sluit je de melding zonder antwoord.

Was je offline of heb je meerdere rapporten achter elkaar verstuurd? Je rapport gaat niet verloren. Je Machine bewaart het en verstuurt het later vanzelf. Tot die tijd staat het onder **Wacht op verzending**.

## Toegang voor support

Ons team kan met je meekijken op je Machine, maar alleen als je daar toestemming voor geeft. Als je een bug meldt met **Supportrapport meesturen** aangevinkt, wordt de toegang ingeschakeld zodra je op **Versturen** tikt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logboeken, instellingen, versies, hoe elke koppeling synchroniseert en recente fouten, opgeschoond zoals in het supportrapport. Nooit je berichten, sleutels, wachtwoorden of de namen van je contacten.
- De toegang wordt pas ingeschakeld nadat je account dit bevestigt. Op je Machine kun je die meteen uitschakelen. Na 24 uur verloopt de toegang vanzelf. Zolang de toegang actief is, zie je dat bij **Instellingen**, **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat ons team meekijkt, wordt dat met het tijdstip vermeld bij **Instellingen**, **Activiteit**. Lees meer bij [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Er wordt een bestand opgeslagen met versies, de controles uit `assistant doctor`, recente logboeken en je instellingen, maar zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Meld een bug in de open-source-app door een issue te openen op [GitHub](https://github.com/Salesflare/TheMachine/issues). Gebruik alleen verzonnen gegevens.
