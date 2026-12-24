---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er fout ging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, machine/upkeep/pacing.py, dashboard.html, sw.js
order: 4
translated: 7a625ebd267ef0ac
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een kort, anoniem bericht over de fout. Zo kunnen we die oplossen voordat iemand de fout meldt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat er wordt verstuurd

Alleen dit, per soort fout:

- de soort fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarbij het misging;
- bij synchronisatie of de pagina van de app: de foutmelding, zonder specifieke gegevens zoals nummers, ID's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt geen foutmelding verstuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak de fout optrad en wanneer dat voor het eerst en het laatst gebeurde.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

De inhoud van je berichten, to-do's, concepten of chats. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Om welk account of welke persoon het ging.

## Waar fouten vandaan komen

- werk op de achtergrond: nieuwe berichten controleren, to-do's voorbereiden, chat, koppelingen en synchronisaties;
- het dashboard in je browser of de app, inclusief fouten die daar aan je worden getoond;
- verzoeken vanuit het dashboard die mislukken of een time-out krijgen: welk verzoek het was, nooit wat het verstuurde;
- mislukte opdrachten van codeerassistenten: alleen de tool en het soort fout, zoals afgemeld of de gebruikslimiet bereikt, in onze eigen bewoordingen;
- de korte test van je AI als die mislukt: de fout van de AI, zonder specifieke gegevens;
- de nachtelijke update op je eigen computer als die mislukt of achterloopt: alleen de stap of reden.

Een controle die stopt omdat de gebruikslimiet van je AI-abonnement is bereikt, is geen fout en wordt niet verstuurd: de controle wacht tot de limiet is gereset. Ook een controle die mislukt omdat je AI is afgemeld, is geen fout: **Wacht op jou** vraagt je om opnieuw in te loggen. Hetzelfde geldt als je provider je eigen API-sleutel weigert of als het tegoed van je account op is: **Wacht op jou** vertelt je wat je moet oplossen.

Als Signal, WhatsApp of Telegram stopt totdat je de koppeling opnieuw maakt, telt dat één keer mee wanneer het stopt, niet bij elke synchronisatie. Op de kaart in **Koppelingen** staat dat je de koppeling opnieuw moet maken.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het label van de fout, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we je kunnen helpen het probleem op te lossen. Verder niets uit de code. Op de kaart van de koppeling staat de volledige foutmelding.

Dezelfde fout wordt bijgehouden, maar niet opnieuw verstuurd. Er wordt maximaal één bundel per 10 minuten verstuurd. We bewaren de gegevens 30 dagen.

## Frequentie beperken

Werk op de achtergrond wordt uitgesteld als de limieten van je AI-abonnement bijna bereikt zijn, zodat er ruimte overblijft voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dat gebeurde: per pauze het uur, welke limiet was bereikt, hoelang die duurde en hoeveel opdrachten wachtten. Er wordt niet vermeld wat die opdrachten inhielden.

## Uitschakelen

Schakel in **Instellingen** onder **Beveiliging** **Foutrapporten versturen** uit. Er wordt niets meer geregistreerd of verstuurd en wat nog klaarstond, wordt verwijderd. Fouten worden nog wel op je eigen Machine getoond, waar je mogelijk een oplossing krijgt.

Zie [Beveiliging en privacy](security-and-privacy.md).
