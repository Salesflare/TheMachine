---
title: Foutrapporten
area: security
summary: Als er iets misgaat, laat je Machine het team van The Machine weten wat er misging en waar in de code. Nooit je berichten, namen of adressen.
covers: error-reports
code: error_feed.py, error_words.py, pacing.py, dashboard.html, sw.js
order: 4
translated: 43c733744b51931a
---
## Wat het is

Als er iets misgaat in The Machine, stuurt je Machine ons team een korte, anonieme melding over de fout, zodat we die kunnen oplossen voordat iemand die meldt. Dit staat standaard aan en vereist [The Machine Network](/network).

## Wat wordt verstuurd

Alleen dit, per type fout:

- het type fout, zoals `KeyError`, en bij een fout in de eigen service van The Machine de stap waarbij die optrad;
- bij synchronisatie of een pagina in de app: de melding zonder specifieke gegevens, zoals getallen, ID's, geciteerde tekst, e-mailadressen, links, bestandspaden, sleutels en woorden die een naam kunnen zijn. Bij een fout in de service zelf wordt geen melding verstuurd;
- waar in de eigen code van The Machine de fout optrad, nooit een map op je computer;
- de appversie, hoe vaak het gebeurde en wanneer het de eerste en laatste keer gebeurde.

Bijvoorbeeld: `IndexError.fault_event`, bij `machine/faults.py:fault_event:246`, versie `05b17ee6ac79`, 1 keer.

## Wat nooit wordt verstuurd

Wat er in je berichten, to-do's, concepten of chats staat. Namen, e-mailadressen, telefoonnummers, links of wachtwoorden. Om welk account of welke persoon het ging.

## Waar fouten vandaan komen

- achtergrondtaken: controles op nieuwe berichten, to-do's klaarmaken, chat, koppelingen en synchronisaties;
- het dashboard, in je browser of de app, inclusief fouten die je te zien kreeg;
- verzoeken vanuit het dashboard die mislukken of niet op tijd worden afgehandeld: welk verzoek, nooit wat het verstuurde;
- mislukte taken van codeeragenten: alleen de tool en het soort fout;
- de korte test van je AI als die mislukt: de fout van de AI, zonder specifieke gegevens.

Een controle die stopt omdat de gebruikslimiet van je AI-abonnement bijna bereikt is, is geen fout en wordt niet verstuurd: die wacht tot de limiet wordt gereset. Ook een controle die mislukt omdat je AI is uitgelogd, is geen fout: **Wacht op jou** vraagt je opnieuw in te loggen.

Een connector die je zelf hebt toegevoegd (je eigen bestand in `connectors/`) verstuurt alleen de naam van de service en het foutlabel, zoals `notes` en `notes_http: HTTP unauthorized`, zodat we kunnen helpen het probleem op te lossen. Verder niets uit de code. Op de kaart van de koppeling staat de volledige foutmelding.

Herhalingen van dezelfde fout worden geteld, maar niet opnieuw verstuurd. Er wordt maximaal één reeks per 10 minuten verstuurd. We bewaren ze 30 dagen.

## Tempo

Achtergrondtaken wachten als de limieten van je AI-abonnement bijna bereikt zijn, zodat er ruimte blijft voor je eigen chats (zie [Je AI-model](model.md)).

Als foutrapporten aanstaan, laat je Machine ons ook één keer per dag weten hoe vaak dat gebeurde. Per pauze wordt vermeld in welk uur die plaatsvond, om welke limiet het ging, hoe lang die duurde en hoeveel taken wachtten. Niet om welke taken het ging.

## Uitzetten

Schakel in **Instellingen** > **Beveiliging** **Foutrapporten versturen** uit. Er wordt niets meer vastgelegd of verstuurd en alles wat klaarstond wordt verwijderd. Fouten blijven zichtbaar op je eigen Machine, waar je Machine een oplossing voor kan voorstellen.

Zie [Beveiliging en privacy](security-and-privacy.md).
