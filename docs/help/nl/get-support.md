---
title: Contact opnemen met support
area: troubleshooting
summary: Meld een bug vanaf je dashboard, schrijf ons of geef ons team een dag lang toegang om mee te kijken op je Machine.
covers: support-bundle, support-access
code: machine/setup/support.py, cli.py, dashboard.html, machine/fleet/core.py
order: 9
translated: 06b58e830789e37b
---
## Schrijf ons

Mail naar support@themachine.computer. Een medewerker antwoordt.

## Een bug melden

Open **Help** en tik op **Een bug melden**. Ook bij een foutmelding staat een knop **Een bug melden**.

1. Beschrijf wat er misging.
2. Voeg een screenshot toe als dat helpt: **Screenshot maken** van het dashboard, of **Afbeelding toevoegen**.
3. Laat **Supportrapport meesturen** aanstaan als dat kan. Het voegt versies, controles en recente fouten toe, maar geen berichten, sleutels of adressen. Zo kan ons team 24 uur lang de logs en instellingen van je Machine bekijken. Lees meer over [Toegang voor support](get-support.md#support-access). Als je het vinkje weghaalt, worden alleen je bericht en screenshot verstuurd.
4. Tik op **Versturen**. Het formulier sluit meteen en het supportrapport wordt automatisch verstuurd.

Daarna nemen wij het over. Een zelfgehoste Machine kan een rapport versturen als hij op het Network zit. Anders laat het formulier dat weten en opent **Een e-mail schrijven** een e-mail aan ons met wat je hebt geschreven.

Je kunt ook gewoon in de chat tegen je Machine zeggen dat er iets mis is. Hij opent dan **Een bug melden** voor je, met jouw woorden en een korte samenvatting al ingevuld. Er wordt niets verstuurd voordat je op **Versturen** tikt.

Zodra we een bug hebben opgelost die je hebt gemeld en je Machine de oplossing uitvoert, laten we dat één keer weten: met een korte melding op je dashboard en een korte e-mail. Een zelfgehoste Machine krijgt dat bericht zodra hij op het Network zit. De e-mail komt zodra de versie met de oplossing beschikbaar is. Daarin staat hoe je nu kunt updaten en of je Machine vanavond zelf wordt bijgewerkt. De melding op je dashboard verschijnt zodra hij de oplossing uitvoert.

In de melding staat de vraag of het nu echt werkt. Tik op **Werkt nu**, of op **Nog niet goed** om te vertellen wat er nog mis is. Voeg eventueel een afbeelding toe. Je bericht wordt als nieuw rapport naar ons gestuurd en gekoppeld aan het eerste rapport. Met **×** sluit je de melding zonder te antwoorden.

Geen internetverbinding of meerdere rapporten achter elkaar verstuurd? Je rapport gaat niet verloren. Je Machine bewaart het en verstuurt het later automatisch. Tot die tijd staat het onder **Wacht op verzending**.

## Toegang voor support

Ons team kan met je meekijken op je Machine, maar alleen nadat je daar toestemming voor hebt gegeven. Als je een bug meldt met **Supportrapport meesturen** ingeschakeld, wordt de toegang ingeschakeld zodra je op **Versturen** tikt. Op je eigen computer moet je Machine [gekoppeld zijn aan je account](friends.md).

- Alleen-lezen: logs, instellingen, versies, hoe elke verbinding synchroniseert en recente fouten, op dezelfde manier ontdaan van gevoelige gegevens als het supportrapport. Nooit je berichten, sleutels, wachtwoorden of wie je contacten zijn.
- De toegang wordt pas ingeschakeld nadat je account dit bevestigt en wordt meteen op je Machine uitgezet. Na 24 uur verloopt de toegang automatisch. Zolang de toegang actief is, zie je dit onder **Instellingen**, **Beveiliging**. Met **Uitzetten** beëindig je de toegang meteen.
- Elke keer dat ons team meekijkt, wordt met het tijdstip vermeld onder **Instellingen**, **Activiteit**. Lees meer over [Activiteit](activity.md).

## Vanaf je eigen computer

Voer `assistant support-bundle` uit. Dit slaat een bestand op met versies, de controles uit `assistant doctor`, recente logs en je instellingen, maar zonder sleutels, tokens, wachtwoorden of adressen. Bekijk het bestand en stuur het daarna naar degene die je helpt.

Meld bugs in de open-source-app door een issue te openen op [GitHub](https://github.com/Salesflare/TheMachine/issues). Gebruik alleen fictieve gegevens.
