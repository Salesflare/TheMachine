---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er fout ging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: e0deabf5ef852e6f
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een korte, anonieme melding over de fout. Zo kunnen we die oplossen voordat iemand hem meldt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat wordt verstuurd

Alleen dit, per type fout:

- het type fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarbij het misging;
- bij synchronisatie of de pagina van de app: de melding, zonder specifieke gegevens zoals getallen, id's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt geen melding meegestuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer dat voor het eerst en voor het laatst gebeurde.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

Wat er in je berichten, to-do's, concepten of chats staat. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Om welk account of welke persoon het ging.

## Waar fouten vandaan komen

- achtergrondtaken: controleren op nieuwe berichten, to-do's voorbereiden, chat, koppelingen en synchronisaties;
- het dashboard, in je browser of de app, inclusief fouten die het je liet zien;
- verzoeken vanuit het dashboard die mislukken of verlopen: welk verzoek, nooit wat het verstuurde;
- taken van codeeragenten die mislukken: alleen de tool en het soort fout, zoals uitgelogd of gebruikslimiet bereikt, in onze eigen woorden;
- de korte test van je AI als die mislukt: de fout van de AI, zonder specifieke gegevens;
- de nachtelijke update op je eigen computer als die mislukt of achterloopt: alleen de stap of reden.

Een controle die stopt omdat de gebruikslimiet van je AI-abonnement is bereikt, is geen fout en wordt niet verstuurd. De controle wacht tot de limiet is gereset. Ook een controle die mislukte omdat je AI is uitgelogd, is geen fout: **Wacht op jou** vraagt je om opnieuw in te loggen. Hetzelfde geldt als je provider je eigen API-sleutel weigert of als het tegoed op je account op is: **Wacht op jou** vertelt je wat je moet oplossen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, wordt dat één keer geteld wanneer de verbinding wegvalt, niet bij elke synchronisatie. De kaart ervan in **Koppelingen** vraagt je om de koppeling opnieuw te maken.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we kunnen helpen de fout op te lossen. Verder wordt er niets uit de code verstuurd. Op de kaart van de koppeling zie je de volledige fout.

Herhaalde fouten worden geteld, maar niet opnieuw verstuurd. Er wordt maximaal één batch per 10 minuten verstuurd. We bewaren de meldingen 30 dagen.

## Belasting

Achtergrondtaken wachten als de limieten van je AI-abonnement bijna bereikt zijn, zodat er ruimte blijft voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dit gebeurde: per pauze het uur, welke limiet, hoelang en hoeveel taken wachtten. Er wordt niets verstuurd over wat die taken inhielden.

## Uitschakelen

Ga in **Instellingen** naar **Beveiliging** en schakel **Foutrapporten versturen** uit. Er wordt niets meer vastgelegd of verstuurd en wat nog in de wachtrij staat, wordt verwijderd. Fouten blijven zichtbaar op je Machine. Hij kan een oplossing voorstellen.

Zie [Beveiliging en privacy](security-and-privacy.md).
