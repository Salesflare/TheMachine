---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, versleuteld opgeslagen mail en niets dat zonder jouw toestemming wordt verstuurd. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: a66fc66804b48b27
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Of je draait hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw toestemming: je Machine leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben zelf geen AI. Je provider werkt onder jouw account en volgens diens voorwaarden.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe delen we een paar algemene tips, niets persoonlijks. We controleren ze voordat ze worden verstuurd. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, delen we het soort fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksgegevens op een gehoste Machine: dagelijks tellen we wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails. We bekijken nooit de inhoud ervan. Ook meten we hoe snel je dashboard opent, alleen de laadtijd, op je telefoon of computer en in de app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt vastgelegd: elke keer dat ons team het rapport of de logs van je gehoste Machine bekijkt. Eigenaren en beheerders van een Fleet zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: we bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel. Ook die sleutel bewaren we, verzegeld en nooit in de back-up.

Wil je zelf ook een sleutel bewaren, gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, zodat wij hem nooit zien. Vanaf die nacht kun je er je back-up en de berichten erin mee openen, zonder ons.

Bij het herstellen van een gehoste Machine blijven ook de gegevens verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgezet. Je Machine bewaart daar een kort overzicht van, zonder inhoud, naast de back-ups. Bij het herstellen wordt dat overzicht toegepast voordat je Machine opstart.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkt herstel (waarvoor support kiest als het overzicht niet volledig kan worden gebruikt) of Koppelingen die na een sleutelwijziging zijn verwijderd.

Back-ups zijn een vangnet, dus bewaar zelf een kopie van wat je niet kwijt wilt: **Alles** via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die jij kiest. Wij hebben er geen kopie van. Je ziet een herstelsleutel één keer. Print hem uit of bewaar hem ergens anders dan op deze computer. Zonder de sleutel kun je de back-up niet openen.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier tekens. Bestaande sleutels met negen groepen blijven werken.

Een herstel zet nooit terug wat je na de back-up hebt verwijderd of uitgezet. Als niet duidelijk is wat er sinds de back-up is veranderd, stopt het herstel, legt het uit waarom en verandert het niets. Als het herstel mislukt of halverwege wordt gestopt, maakt het alles ongedaan wat het heeft teruggezet. Na een crash of stroomuitval geeft het herstel dat aan: verplaats de gegevensmap en probeer het herstel opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Alles waarop het herstel nog kan vertrouwen, wordt teruggezet. Maar sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom worden gekoppelde AI's uitgeschakeld, wachten vervolgacties en inzichten op jou en vraagt **Altijd** van een Fleet eerst om je toestemming. Korte feiten vallen onder **Nooit**.

Ook alles wat namens jou wordt gedeeld, staat uit: delen via Team-Graph, de Network, werken in de second brain, wat andere Machines mogen vragen, werkcontacten opzoeken en delen welke vragen aan Help worden gesteld. Er wordt niets verwijderd en Doe het blijft zoals jij het hebt ingesteld. Wat behouden of teruggezet is, staat met naam onder **Back-up**: kies per item **Houden** of **Terugzetten**.

Je kunt ook een export van **Alles** met een wachtwoordzin gebruiken: bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de instellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Je geschiedenis blijft volledig bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een dashboard van een gehoste Machine heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een code uit een authenticator-app invoeren.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat opent en scan de code. Daarna kun je een passkey voor het nieuwe apparaat toevoegen.

Geen telefoon bij je? Vraag een link per e-mail aan via **Geen telefoon bij je? Een link per e-mail** en druk op **Stuur me een link**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, is 15 minuten geldig en werkt alleen nadat je op dat apparaat met Google of Microsoft bent ingelogd. Je kunt er maximaal 3 per uur krijgen. Elke keer dat op deze manier een passkey wordt toegevoegd, krijg je een e-mail.

## Koppelingen

In het artikel over elke Koppeling staat welke gegevens die leest en wat ermee kan worden verstuurd. Je kunt elke Koppeling op elk moment loskoppelen. Zie [Koppelingen](connections.md).

## Hulp

Help draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag gaat naar het team van The Machine, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
