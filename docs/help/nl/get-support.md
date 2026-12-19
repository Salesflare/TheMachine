---
title: Contact opnemen met support
area: troubleshooting
summary: Meld een bug vanaf je dashboard, mail ons of geef ons team een dag toegang tot je Machine.
covers: support-bundle, support-access
code: support.py, cli.py, dashboard.html, fleet.py
order: 9
translated: a044791932ae3291
---
## Mail ons

Mail naar support@themachine.computer. Je krijgt antwoord van een medewerker.

## Een bug melden

Open **Help** en tik op **Een bug melden**. Een foutmelding heeft ook een knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg een screenshot toe als dat helpt: maak een **Screenshot maken** van het dashboard of tik op **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** ingeschakeld als dat kan. Het voegt versies, controles en recente fouten toe, maar geen berichten, sleutels of adressen. Ook kan ons team dan 24 uur lang de logs en instellingen van je Machine bekijken. Lees meer bij [Toegang voor support](get-support.md#support-access). Als je het vinkje weghaalt, worden alleen je bericht en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt automatisch verstuurd.

Daarna pakken wij het verder op. Een zelfgehoste Machine kan een bug melden als hij op de Network staat. Zo niet, mail ons dan.

Je kunt ook in de chat aan je Machine vertellen dat er iets mis is. Hij opent dan **Een bug melden** voor je, met jouw woorden en een korte samenvatting alvast ingevuld. Er wordt niets verstuurd totdat je op **Versturen** tikt.

Zodra we een bug hebben opgelost die je hebt gemeld en je Machine de oplossing uitvoert, laten we je dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelfgehoste Machine krijgt dit te horen zodra hij op de Network staat. De e-mail komt dan zodra de release met de oplossing beschikbaar is. Daarin staat hoe je nu kunt updaten en of je Machine zichzelf vanavond bijwerkt. De melding op je dashboard verschijnt zodra hij de oplossing uitvoert.

In de melding staat de vraag of het nu echt werkt. Tik op **Werkt nu** of op **Nog niet goed** om te vertellen wat er nog mis is. Je kunt ook een afbeelding toevoegen als dat helpt. Je reactie wordt als een nieuwe melding naar ons gestuurd, gekoppeld aan de eerste. Met **×** sluit je de melding zonder te antwoorden.

Geen verbinding, of meerdere meldingen achter elkaar verstuurd? Je melding gaat niet verloren. Je Machine bewaart hem en verstuurt hem later automatisch. Tot die tijd staat hij onder **Wacht op verzending**.

## Toegang voor support

Ons team kan je helpen door je Machine te bekijken, maar alleen als je daar toestemming voor geeft. Als je een bug meldt met **Supportrapport meesturen** ingeschakeld, wordt de toegang aangezet zodra je op **Versturen** tikt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logs, instellingen, versies, hoe elke verbinding synchroniseert en recente fouten, opgeschoond zoals in het supportrapport. Nooit je berichten, sleutels, wachtwoorden of wie je contacten zijn.
- De toegang wordt pas aangezet nadat je account dit bevestigt, en op je Machine meteen uitgezet. Na 24 uur wordt de toegang automatisch beëindigd. Zolang de toegang aanstaat, zie je dat bij **Instellingen** > **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat iemand meekijkt, wordt met het tijdstip vermeld bij **Instellingen** > **Activiteit**. Lees meer bij [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Hiermee wordt een bestand opgeslagen met versies, de controles uit `assistant doctor`, recente logs en je instellingen, zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Meld een bug in de open-source-app door een issue te openen op [GitHub](https://github.com/Salesflare/TheMachine/issues). Gebruik alleen verzonnen gegevens.
