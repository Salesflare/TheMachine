---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er misging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 14aa05877f25473b
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een kort, anoniem bericht over de fout. Zo kunnen we die oplossen voordat iemand de fout meldt. Deze functie staat standaard aan en vereist [The Machine Network](/network).

## Wat er wordt verstuurd

Alleen dit, per soort fout:

- de soort fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarin die optrad;
- bij synchronisatie of een pagina in de app: de foutmelding zonder specifieke gegevens, zoals getallen, id's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt geen melding verstuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer dat voor het eerst en voor het laatst gebeurde.

Bijvoorbeeld: `IndexError.fault_event`, op `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

De inhoud van je berichten, to-do's, concepten of chats. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Over welk account of welke persoon het ging.

## Waar fouten vandaan komen

- achtergrondtaken: controleren op nieuwe berichten, to-do's voorbereiden, chats, koppelingen en synchronisaties;
- het dashboard, in je browser of de app, inclusief fouten die aan je zijn getoond;
- mislukte of verlopen verzoeken vanuit het dashboard: welk verzoek het was, nooit wat het heeft verstuurd;
- mislukte taken van codeeragenten: alleen de tool en het soort fout;
- de korte test van je AI als die mislukt: de fout van de AI, zonder specifieke gegevens.

Een controle die stopt omdat je AI-plan de gebruikslimiet heeft bereikt, is geen fout en wordt niet verstuurd: hij wacht tot de limiet wordt gereset. Dat geldt ook voor een controle die mislukt omdat je niet bent ingelogd bij je AI: **Wacht op jou** vraagt je om opnieuw in te loggen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, wordt dat één keer geteld wanneer de verbinding stopt, niet bij elke synchronisatie. Op de kaart in **Koppelingen** wordt gevraagd om de koppeling opnieuw te maken.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we kunnen helpen het probleem op te lossen. Verder wordt er niets uit de code verstuurd. Op de verbindingskaart staat de volledige fout.

Dezelfde fout wordt opnieuw geteld, maar niet nog een keer verstuurd. Er wordt maximaal één batch per 10 minuten verstuurd. We bewaren die 30 dagen.

## Vertraging

Achtergrondtaken wachten wanneer de limieten van je AI-plan bijna bereikt zijn. Zo blijft er ruimte voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dat is gebeurd: per pauze het uur, de limiet, de duur en het aantal wachtende taken. Er wordt niets over de inhoud van de taken verstuurd.

## Uitschakelen

Ga in **Instellingen** naar **Beveiliging** en schakel **Foutrapporten versturen** uit. Er wordt niets meer vastgelegd of verstuurd en wat nog klaarstond, wordt verwijderd. Fouten blijven zichtbaar op je eigen Machine. Hij kan een oplossing voorstellen.

Zie [Beveiliging en privacy](security-and-privacy.md).
