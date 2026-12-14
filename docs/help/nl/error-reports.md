---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er fout ging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: da0ef0291f378c40
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een korte, anonieme melding over de fout. Zo kunnen we die oplossen voordat iemand de fout meldt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat wordt verstuurd

Alleen dit, per soort fout:

- het soort fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarin die optrad;
- bij een synchronisatie of de pagina van de app: de foutmelding, waarbij alles wat specifiek is eruit is gehaald, zoals getallen, ID's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en elk woord dat een naam kan zijn. Bij een fout in de service zelf wordt helemaal geen foutmelding verstuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer dat voor het eerst en het laatst was.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

De inhoud van je berichten, to-do's, concepten of chats. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Over welk account of welke persoon het ging.

## Waar fouten vandaan komen

- achtergrondtaken: controleren op nieuwe berichten, to-do's klaarmaken, chat, koppelingen en synchronisaties;
- het dashboard, in je browser of de app, inclusief fouten die daarin werden getoond;
- mislukte of verlopen aanvragen vanuit het dashboard: welke aanvraag, nooit wat die heeft verstuurd;
- mislukte taken van codeeragenten: alleen de tool en het soort fout, zoals uitgelogd of de gebruikslimiet bereikt, in onze eigen woorden;
- de korte test van je AI als die mislukt: de fout van de AI, waarbij alles wat specifiek is eruit is gehaald;
- de nachtelijke update op je eigen computer als die mislukt of achterloopt: alleen de stap of reden.

Een controle die stopt omdat je AI-abonnement de gebruikslimiet heeft bereikt, is geen fout en wordt niet verstuurd. De controle wacht tot de limiet is gereset. Ook een controle die mislukt omdat je AI is uitgelogd, is geen fout. **Wacht op jou** vraagt je opnieuw in te loggen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, wordt dat één keer geteld, op het moment dat het stopt, niet bij elke synchronisatie. De kaart ervan in **Koppelingen** vraagt je om opnieuw te koppelen.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we kunnen helpen de fout op te lossen. Verder niets uit de code. Op de bijbehorende verbindingskaart staat de volledige fout.

Dezelfde fout wordt geteld als die opnieuw optreedt, maar niet opnieuw verstuurd. Er wordt hoogstens één batch per 10 minuten verstuurd. We bewaren de meldingen 30 dagen.

## Tussenpozen

Achtergrondtaken wachten als de limieten van je AI-abonnement bijna bereikt zijn, zodat er ruimte overblijft voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dat is gebeurd: per pauze het uur, welke limiet, hoe lang de pauze duurde en hoeveel taken hebben gewacht. Er wordt niets verstuurd over wat die taken deden.

## Uitzetten

Ga in **Instellingen** naar **Beveiliging** en schakel **Foutrapporten versturen** uit. Er wordt niets meer vastgelegd of verstuurd en wat nog klaarstond, wordt verwijderd. Fouten blijven op je eigen Machine zichtbaar, waar je een oplossing kunt krijgen.

Zie [Beveiliging en privacy](security-and-privacy.md).
