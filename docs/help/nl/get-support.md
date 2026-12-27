---
title: Hulp krijgen
area: troubleshooting
summary: Meld een bug via je dashboard, mail ons of geef ons team een dag lang toegang tot je Machine.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 3ecee5046f94d791
---
## Contact opnemen

Mail naar support@themachine.computer. Je krijgt antwoord van een medewerker.

## Een bug melden

Open **Help** en kies **Een bug melden**. Bij een foutmelding staat ook een knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg zo nodig een screenshot toe: maak een **Screenshot maken** van het dashboard of kies **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** aanstaan als dat kan. Zo worden versies, controles en recente fouten toegevoegd, maar geen berichten, sleutels of adressen. Ook kan ons team 24 uur lang de logs en instellingen van je Machine bekijken. Lees meer over [Toegang voor support](get-support.md#support-access). Als je het vinkje weghaalt, worden alleen je bericht en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt daarna automatisch verstuurd.

Daarna nemen wij het over. Een zelf gehoste Machine kan een bugmelding versturen wanneer hij op het Network staat. Zo niet, mail ons dan.

Je kunt ook in de chat aan je Machine vertellen dat er iets mis is. Hij opent dan **Een bug melden** voor je, met jouw woorden en een korte samenvatting ingevuld. Er wordt niets verstuurd totdat je op **Versturen** tikt.

Zodra we een bug hebben opgelost die je hebt gemeld en je Machine de oplossing uitvoert, laten we je dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelf gehoste Machine krijgt dit bericht zodra hij op het Network staat. De e-mail wordt verstuurd zodra de release met de oplossing beschikbaar is. Daarin staat hoe je meteen kunt updaten en of je Machine die nacht automatisch wordt bijgewerkt. De melding op je dashboard verschijnt zodra je Machine de oplossing uitvoert.

In de melding staat de vraag of het nu echt werkt. Tik op **Werkt nu** of op **Nog niet goed** om te vertellen wat er nog niet klopt. Je kunt ook een afbeelding toevoegen als dat helpt. Je reactie wordt naar ons verstuurd als een nieuwe melding, gekoppeld aan de eerste. Met **×** sluit je de melding zonder te reageren.

Geen verbinding of meerdere meldingen achter elkaar verstuurd? Je melding gaat niet verloren. Je Machine bewaart hem en verstuurt hem later automatisch. Tot die tijd staat hij onder **Wacht op verzending**.

## Toegang voor support

Ons team kan je helpen door op je Machine mee te kijken, maar alleen als je daar toestemming voor geeft. Als je een bug meldt met **Supportrapport meesturen** ingeschakeld, wordt de toegang aangezet wanneer je op **Versturen** drukt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logs, instellingen, versies, hoe elke koppeling synchroniseert en recente fouten, opgeschoond zoals in het supportrapport. Nooit je berichten, sleutels, wachtwoorden of wie je contacten zijn.
- De toegang wordt pas ingeschakeld nadat je account dit bevestigt. Je kunt hem meteen uitschakelen op je Machine. Na 24 uur wordt de toegang automatisch beëindigd. Zolang de toegang aanstaat, zie je dat onder **Instellingen** en **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat ons team meekijkt, wordt dat met het tijdstip vermeld onder **Instellingen** en **Activiteit**. Lees meer over [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Dit slaat een bestand op met versies, de controles uit `assistant doctor`, recente logs en je instellingen, zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Meld een bug in de open-source-app via [GitHub](https://github.com/Salesflare/TheMachine/issues). Gebruik daarbij alleen verzonnen gegevens.
