---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er fout ging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: machine/error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 8b0d806689c08c28
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een korte, anonieme melding over de fout, zodat we die kunnen oplossen voordat iemand er melding van maakt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat wordt verstuurd

Alleen dit, per soort fout:

- de soort fout, zoals `KeyError`, en bij een fout in The Machine zelf de stap waarin die optrad;
- bij synchronisatie of de app-pagina de foutmelding, waarbij specifieke gegevens zijn verwijderd: nummers, id's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt geen melding meegestuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer die voor het eerst en voor het laatst optrad.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

Wat er in je berichten, to-do's, concepten of chats staat. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Om welk account of welke persoon het ging.

## Waar fouten vandaan komen

- werk op de achtergrond: controles op nieuwe berichten, to-do's voorbereiden, chat, koppelingen en synchronisaties;
- het dashboard, in je browser of in de app, inclusief fouten die daar worden getoond;
- verzoeken vanuit het dashboard die mislukken of verlopen: welk verzoek, nooit wat het verstuurde;
- mislukte opdrachten van codeeragenten: alleen de tool en het soort fout, zoals uitgelogd of gebruikslimiet bereikt, omschreven in onze eigen woorden;
- de korte test van je AI als die mislukt: de fout van de AI, met specifieke gegevens eruit gehaald;
- de nachtelijke update op je eigen computer als die mislukt of achterloopt: alleen de stap of reden.

Een controle die stopt omdat de gebruikslimiet van je AI-abonnement is bereikt, is geen fout en wordt niet verstuurd. De controle wacht tot de limiet is gereset. Dat geldt ook voor een controle die mislukt omdat je AI is uitgelogd: **Wacht op jou** vraagt je om opnieuw in te loggen. Ook een fout doordat je provider je eigen API-sleutel weigert, of doordat het tegoed op je account op is, wordt niet verstuurd: **Wacht op jou** vertelt je wat je moet oplossen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, wordt dat één keer geteld wanneer de verbinding wegvalt, niet bij elke synchronisatie. Op de kaart in **Koppelingen** wordt gevraagd om de koppeling opnieuw te maken.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) stuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we je kunnen helpen het probleem op te lossen. Verder wordt niets uit de code verstuurd. Op de kaart van de koppeling staat de volledige foutmelding.

Dezelfde fout wordt opnieuw geteld, maar niet nog eens verstuurd. Er wordt maximaal één batch per 10 minuten verstuurd. We bewaren de meldingen 30 dagen.

## Vertraging

Werk op de achtergrond wacht wanneer de limieten van je AI-abonnement bijna zijn bereikt, zodat er ruimte blijft voor je eigen chats (zie [Je AI-model](model.md)).

Terwijl foutrapporten worden verstuurd, laat je Machine ons ook één keer per dag weten hoe vaak dat is gebeurd: per pauze, het uur, welke limiet, hoelang en hoeveel taken hebben gewacht. Er wordt niet verstuurd waar die taken over gingen.

## Uitzetten

Schakel in **Instellingen** bij **Beveiliging** **Help The Machine verbeteren** uit. Dit stopt ook het delen van [inzichten en stemmen](share-learnings.md) en Help-onderwerpen. Er wordt niets meer vastgelegd of verstuurd en wat nog wacht, wordt verwijderd. Fouten blijven zichtbaar op je eigen Machine, die een oplossing kan voorstellen.

Zie [Beveiliging en privacy](security-and-privacy.md).
