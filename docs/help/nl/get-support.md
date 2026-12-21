---
title: Hulp krijgen
area: troubleshooting
summary: Meld een bug via je dashboard, stuur ons een e-mail of geef ons team een dag toegang tot je Machine.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 8cb27bcdaf480788
---
## Schrijf ons

Mail naar support@themachine.computer. Een medewerker antwoordt.

## Een bug melden

Open **Help** en kies **Een bug melden**. Ook bij een foutmelding staat de knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg zo nodig een screenshot toe: maak een **Screenshot maken** van het dashboard of kies **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** ingeschakeld als dat kan. Het voegt versies, controles en recente fouten toe, zonder berichten, sleutels of adressen. Zo kan ons team 24 uur lang de logs en instellingen van je Machine bekijken. Lees meer over [Toegang voor support](get-support.md#support-access). Als deze optie niet is aangevinkt, worden alleen je beschrijving en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt daarna automatisch verstuurd.

Daarna nemen wij het over. Een zelfgehoste Machine kan een rapport versturen zodra hij op het Network zit. Schrijf ons anders.

Je kunt je Machine ook in de chat vertellen dat er iets mis is. Hij opent dan **Een bug melden** voor je en vult je woorden en een korte samenvatting in. Er wordt niets verstuurd totdat je op **Versturen** tikt.

Zodra we een bug die je hebt gemeld oplossen en je Machine de oplossing uitvoert, laten we je dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelfgehoste Machine krijgt dit bericht zodra hij op het Network zit. In dat geval ontvang je de e-mail zodra de release met de oplossing beschikbaar is. Daarin staat hoe je nu kunt updaten en of je Machine zichzelf vanavond bijwerkt. De melding op je dashboard verschijnt zodra je Machine de oplossing uitvoert.

In de melding staat de vraag of het nu echt werkt. Tik op **Werkt nu** of op **Nog niet goed** om te vertellen wat er nog niet klopt. Je kunt zo nodig een afbeelding toevoegen. Je reactie wordt als een nieuw rapport naar ons gestuurd, gekoppeld aan het eerste rapport. Met **×** sluit je de melding zonder te antwoorden.

Ben je offline of heb je meerdere rapporten achter elkaar verstuurd? Je rapport raakt niet kwijt. Je Machine bewaart het en verstuurt het later automatisch. Tot die tijd staat het onder **Wacht op verzending**.

## Toegang voor support

Ons team kan je helpen door je Machine te bekijken, maar alleen als je daar toestemming voor geeft. Als je een bug meldt terwijl **Supportrapport meesturen** is ingeschakeld, wordt de toegang geactiveerd zodra je op **Versturen** drukt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logs, instellingen, versies, hoe elke verbinding synchroniseert en recente fouten, opgeschoond zoals in het supportrapport. Nooit je berichten, sleutels, wachtwoorden of wie je contactpersonen zijn.
- De toegang wordt pas geactiveerd nadat je account dit bevestigt. Je kunt hem meteen uitschakelen op je Machine. Na 24 uur verloopt de toegang automatisch. Zolang de toegang actief is, zie je dit onder **Instellingen**, **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat ons team meekijkt, wordt dat met het tijdstip vermeld onder **Instellingen**, **Activiteit**. Lees meer over [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Hiermee wordt een bestand opgeslagen met versies, de controles uit `assistant doctor`, recente logs en je instellingen, zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Meld bugs in de open-source-app via een issue op [GitHub](https://github.com/Salesflare/TheMachine/issues), met alleen fictieve gegevens.
