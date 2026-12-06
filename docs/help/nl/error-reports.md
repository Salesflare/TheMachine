---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er misging en waar in de code. Nooit wat er in je berichten staat, of je namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: cb79f8a995350fdb
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een kort, anoniem bericht over de fout. Zo kunnen we die oplossen voordat iemand hem meldt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat er wordt verstuurd

Alleen deze gegevens, per soort fout:

- het soort fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarin de fout optrad;
- bij een synchronisatie of een pagina in de app: het foutbericht, ontdaan van specifieke gegevens zoals nummers, id's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt helemaal geen bericht verstuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer dat voor het eerst en laatst gebeurde.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat er nooit wordt verstuurd

De inhoud van je berichten, to-do's, concepten of chats. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Om welk account of welke persoon het ging.

## Waar fouten vandaan komen

- achtergrondtaken: controleren op nieuwe berichten, to-do's voorbereiden, chat, koppelingen en synchronisaties;
- het dashboard in je browser of de app, inclusief fouten die je te zien kreeg;
- verzoeken vanuit het dashboard die mislukken of een time-out krijgen: welk verzoek het was, nooit wat het verstuurde;
- taken van codeeragenten die mislukken: alleen de tool en het soort fout, zoals uitgelogd of de gebruikslimiet bereikt, in onze eigen bewoordingen;
- de korte test van je AI als die mislukt: de fout van de AI, ontdaan van specifieke gegevens.

Een controle die stopt bij de gebruikslimiet van je AI-abonnement is geen fout en wordt niet verstuurd. De controle wacht tot de limiet wordt gereset. Een controle die mislukt omdat je AI is uitgelogd, is ook geen fout: **Wacht op jou** vraagt je opnieuw in te loggen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, wordt dat één keer geteld wanneer het stopt, niet bij elke synchronisatie. Op de bijbehorende kaart in **Koppelingen** staat dat je de koppeling opnieuw moet maken.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we kunnen helpen de fout op te lossen. Verder niets uit de code. Op de kaart van de koppeling staat de volledige fout.

Herhalingen van dezelfde fout worden geteld, maar niet opnieuw verstuurd. Er wordt maximaal één batch per 10 minuten verstuurd. We bewaren de gegevens 30 dagen.

## Interval

Achtergrondtaken wachten wanneer de limieten van je AI-abonnement bijna bereikt zijn, zodat er ruimte blijft voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dit gebeurde: per pauze het uur, welke limiet, hoe lang die duurde en hoeveel taken wachtten. Niet waar de taken over gingen.

## Uitzetten

Schakel in **Instellingen** onder **Beveiliging** de optie **Foutrapporten versturen** uit. Er worden dan geen nieuwe gegevens vastgelegd of verstuurd en wat nog klaarstond, wordt verwijderd. Fouten blijven zichtbaar op je eigen Machine, die een oplossing kan voorstellen.

Zie [Beveiliging en privacy](security-and-privacy.md).
