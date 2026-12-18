---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, mail versleuteld opgeslagen en niets wordt verstuurd zonder jouw toestemming. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3a29681b14f71494
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Of draai hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw toestemming: je Machine leest en maakt concepten, jij beslist wat de deur uitgaat. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we trainen geen AI-modellen. Je provider werkt onder jouw account en de voorwaarden van die provider. Als je kiest voor Inbegrepen AI, draait die op Microsoft Azure OpenAI in de EU.
- Inzichten delen met het team, tenzij je dit uitzet: af en toe worden een paar algemene tips gedeeld, niets persoonlijks, en die worden gecontroleerd voordat ze worden verstuurd. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je dit uitzet: als er iets misgaat, wordt het type fout en de plek in de code gedeeld. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruikstellingen op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan (zoals geopende to-do's of verstuurde e-mails), nooit de inhoud ervan. Ook wordt bijgehouden wanneer je The Machine voor het laatst hebt gebruikt en wanneer je voor het laatst een to-do hebt afgehandeld, en hoe snel je dashboard opent (alleen laadtijden, op telefoon of computer, in de app of browser).
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups ervan met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: telkens wanneer iemand uit ons team het rapport of de logboeken van je gehoste Machine bekijkt. Eigenaren en beheerders van Fleet zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij wordt verstuurd en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een Machine te herstellen die niet meer werkt: wij bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel. Ook die sleutel bewaren we apart en die zit nooit in de back-up.

Wil je ook zelf een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je er zelf je back-up en de berichten daarin mee openen.

Als je een gehoste Machine herstelt, blijven ook gegevens verwijderd of uitgezet die je na de back-up hebt verwijderd of uitgezet. Je Machine bewaart daarvan een kort overzicht, zonder inhoud, naast de back-ups. Bij het herstellen wordt dit overzicht toegepast voordat je Machine start.

Dit overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkt herstel (de keuze van support wanneer het overzicht niet volledig kan worden toegepast) of Koppelingen die zijn verwijderd nadat de sleutel is gewijzigd.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van gegevens die je niet wilt verliezen: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je zelf kiest. Wij hebben geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder de sleutel kun je de back-up niet openen.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier tekens. Bestaande sleutels met negen groepen werken nog steeds.

Bij een herstel worden gegevens die je na de back-up hebt verwijderd of uitgezet nooit teruggezet. Als niet kan worden vastgesteld wat er na de back-up is veranderd, stopt het herstel. Je krijgt te zien waarom en er wordt niets gewijzigd. Als het herstel mislukt of halverwege wordt gestopt, worden alle wijzigingen ongedaan gemaakt. Na een crash of stroomstoring geeft het herstel dit aan: verplaats de gegevensmap en probeer het herstel opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Alles wat nog betrouwbaar is, wordt toegepast. Maar sommige gegevens die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom worden gekoppelde AI's uitgezet en wachten vervolgacties en inzichten op jou. Bij een Fleet vraagt **Altijd** het eerst aan je (korte feiten gaan naar **Nooit**).

Ook alles wat voor jou wordt gedeeld, wordt uitgezet: delen met Team-Graph, de Network, werken in het tweede brein, wat andere Machines mogen vragen, werkcontacten opzoeken en delen wat aan Help wordt gevraagd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Wat is bewaard of uitgezet, staat bij naam onder **Back-up**: **Houden** of **Terugzetten**.

Je kunt ook een export van **Alles** met een wachtwoordzin gebruiken: bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de huidige standaardinstellingen. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Je volledige geschiedenis blijft bewaard, net als bij Standaard. De beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een Google- of Microsoft-login plus een code van een authenticator-app.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat wordt geopend en scan de code. Daarna kun je een passkey toevoegen voor het nieuwe apparaat.

Geen telefoon bij je? Open **Geen telefoon bij je? Stuur me een e-maillink** en druk op **Stuur me een link**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang en alleen nadat je op dat apparaat bent ingelogd met Google of Microsoft. Je kunt maximaal 3 links per uur krijgen. Elke keer dat op deze manier een passkey wordt toegevoegd, ontvang je een e-mail.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en wat die kan versturen. Je kunt elke koppeling op elk moment verbreken. Zie [Koppelingen](connections.md).

## Hulp

Help draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt naar het The Machine-team gestuurd, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
