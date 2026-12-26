---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, versleutelde mail en niets wordt verstuurd zonder jouw toestemming. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 27660a1192017cc5
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en nooit gedeeld. Of gebruik je eigen computer.
- We lezen je mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw toestemming: je Machine leest en maakt concepten, jij beslist wat er wordt verstuurd. Bekijk [Doe het](do-it.md).
- Niet gebruikt om AI te trainen: we trainen geen AI-modellen. Je provider werkt onder jouw account en de voorwaarden van die provider. Als je kiest voor Included AI, draait die op Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt.
- Inzichten voor het team, tenzij je ze uitzet: af en toe een paar algemene tips, niets persoonlijks, die eerst worden gecontroleerd. Bekijk [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je ze uitzet: als er iets misgaat, het soort fout en waar die in de code zit. Nooit je berichten, namen of adressen. Bekijk [Foutrapporten](error-reports.md).
- Gebruikstellingen op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan (zoals geopende to-do's of verstuurde mails), nooit de inhoud ervan, het tijdstip waarop je The Machine voor het laatst hebt gebruikt en voor het laatst een to-do hebt afgehandeld, hoe snel je dashboard opent (alleen laadtijden, op telefoon of computer, in de app of browser) en hoe snel je Machine zelf werkt (een paar aantallen per dag: hoe vaak en hoe lang, en alleen een ruwe indicatie of er weinig of veel berichten zijn).
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Bekijk [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: telkens wanneer iemand uit ons team het rapport of de logboeken van je gehoste Machine bekijkt. Eigenaren en beheerders van Fleet zien dit onder **Activiteit**. Bekijk [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een Machine te herstellen die niet meer werkt: wij hebben de sleutel, los van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel. Ook die hebben wij. De sleutel is verzegeld en staat nooit in de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je met de sleutel je back-up en de berichten erin openen zonder ons.

Een herstel van een gehoste Machine houdt ook bij wat je na de back-up hebt verwijderd of uitgezet. Je Machine bewaart daar een korte registratie van, zonder inhoud, naast de back-ups. Bij het herstellen wordt die registratie toegepast voordat je Machine start.

Die registratie geldt niet voor de laatste 30 minuten voordat een server verloren ging, voor een beperkt herstel (als support daarvoor kiest omdat de registratie niet volledig kan worden gebruikt) of voor koppelingen die na een sleutelwijziging zijn verwijderd.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Bekijk [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht gaat er een versleutelde kopie naar een andere schijf of server die je kiest. Wij hebben geen kopie. Je ziet een herstelsleutel één keer: druk hem af of bewaar hem ergens anders dan op deze computer. Zonder de sleutel kan de back-up niet worden geopend.

Als een back-up mislukt, bijvoorbeeld omdat de schijf niet is aangesloten, wordt het een paar uur later opnieuw geprobeerd. Na drie dagen zonder back-up krijg je één to-do, **Je back-up moet worden gecontroleerd**, met de reden.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier tekens. Bestaande sleutels met negen groepen blijven werken.

Bij een herstel worden gegevens die je na de back-up hebt verwijderd of uitgezet nooit teruggezet. Als niet kan worden vastgesteld wat er sinds de back-up is veranderd, wordt het herstel gestopt. Je krijgt te zien waarom en er wordt niets gewijzigd. Als het herstel mislukt of halverwege wordt gestopt, worden alle wijzigingen ongedaan gemaakt. Na een crash of stroomstoring meldt het herstel dit: verplaats de gegevensmap en probeer het herstel opnieuw.

Wil je toch herstellen? Voeg `--restricted` toe. Alles wat nog betrouwbaar is, wordt toegepast. Maar sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom staan gekoppelde AI's uit, wachten vervolgacties en inzichten op je en vraagt een Fleet met **Altijd** eerst om je toestemming (korte feiten gaan naar **Nooit**).

Delen staat ook uit: Team-Graph-delen, de Network, Werk in het tweede brein, wat andere Machines mogen opvragen, werkcontacten opzoeken en delen waarvoor Hulp wordt gevraagd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Wat behouden of uitgezet is, staat met naam onder **Back-up**: elk onderdeel staat op **Houden** of **Terugzetten**.

Je kunt ook een export van **Alles** met een wachtwoordzin gebruiken: bewaar die op een andere schijf en importeer hem om te herstellen. Bekijk [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

Met **Standaard** blijven de huidige standaardinstellingen gelden. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Je hele geschiedenis blijft bewaard, net als bij Standaard. De beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Bekijk [Veiligheidsniveaus](security-levels.md).

## Inloggen

Voor het dashboard van een gehoste Machine heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een verificatiecode uit een authenticator-app invoeren.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat verschijnt en scan de code. Daarna kun je een passkey toevoegen voor het nieuwe apparaat.

Geen telefoon bij je? Open **Geen telefoon bij je? Ontvang een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang, en alleen nadat je op dat apparaat met Google of Microsoft bent ingelogd. Je kunt maximaal 3 links per uur krijgen. Je ontvangt telkens een e-mail wanneer op deze manier een passkey wordt toegevoegd.

Authenticator-app kwijt? Log in met Google of Microsoft. Open op de pagina waar om je code wordt gevraagd **Authenticator-app kwijt?** en druk op **Stuur me een link per e-mail**. De link werkt op dezelfde manier. Je oude authenticator-app blijft werken totdat je op je accountpagina onder **Beveiliging** op **Authenticator-app verwijderen** drukt.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment loskoppelen. Bekijk [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt met het The Machine-team gedeeld, nooit je woorden. Bekijk [Hulp vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
