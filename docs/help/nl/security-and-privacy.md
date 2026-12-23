---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, mail versleuteld opgeslagen en niets verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: e86d26184149753c
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Of je draait hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: je Machine leest en maakt concepten, jij beslist wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we trainen geen AI-modellen. Je provider werkt onder jouw account en de voorwaarden van die provider. Als je kiest voor Included AI, draait het op Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt.
- Inzichten voor het team, tenzij je dit uitzet: af en toe een paar algemene tips, niets persoonlijks, die worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je dit uitzet: als er iets misgaat, het type fout en waar die in de code optreedt. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan (zoals geopende to-do's of verstuurde e-mails), nooit de inhoud ervan, het tijdstip waarop je The Machine voor het laatst hebt gebruikt en een to-do voor het laatst hebt afgehandeld, hoe snel je dashboard opent (alleen laadtijden, op je telefoon of computer, in de app of browser) en hoe snel je Machine zelf werkt (een paar cijfers per dag: hoe vaak en hoe lang, en alleen een ruwe indicatie of er weinig of veel berichten worden verwerkt).
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups ervan met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: elke keer dat iemand uit ons team het rapport of de logboeken van je gehoste Machine bekijkt. Eigenaars van een Fleet en beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd als je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: we bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel die we ook bewaren, verzegeld, en die nooit in de back-up staat.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** via **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, zodat wij hem nooit zien. Vanaf die nacht kun je er je back-up en de berichten daarin mee openen, zonder ons.

Bij het herstellen van een gehoste Machine blijven ook de dingen verwijderd of uitgezet die je na de back-up hebt verwijderd of uitgezet. Je Machine bewaart er een kort overzicht van, zonder inhoud, naast de back-ups. Bij het herstellen wordt dit overzicht toegepast voordat je Machine start.

Dat overzicht geldt niet voor de laatste 30 minuten voordat een server verloren gaat, voor een beperkt herstel (een keuze van support als het overzicht niet volledig kan worden gebruikt) of voor koppelingen die na een wijziging van de sleutel zijn verwijderd.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet wilt kwijtraken: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt er een versleutelde kopie opgeslagen op een andere schijf of server die jij kiest. Wij hebben geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Als een back-up 's nachts mislukt, bijvoorbeeld omdat de schijf niet is aangesloten, wordt het een paar uur later opnieuw geprobeerd. Na drie dagen zonder back-up krijg je één to-do, **Je back-up moet worden gecontroleerd**, met de reden.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier. Bestaande sleutels met negen groepen blijven werken.

Bij het herstellen worden dingen die je na de back-up hebt verwijderd of uitgezet nooit teruggezet. Als niet kan worden vastgesteld wat er sinds de back-up is veranderd, stopt het herstel, wordt uitgelegd waarom en verandert er niets. Als het herstel mislukt of halverwege wordt gestopt, wordt alles wat het heeft teruggezet weer teruggedraaid. Na een crash of stroomuitval geeft het herstel dat aan: verplaats de gegevensmap en herstel daarna opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Alles wat nog vertrouwd kan worden, wordt toegepast, maar sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom staan gekoppelde AI's uit, wachten follow-ups en inzichten op jou en vraagt een Fleet met **Altijd** eerst om je toestemming (korte feiten gaan naar **Nooit**).

Ook alles waarmee je deelt, staat uit: delen met Team-Graph, de Network, Work in het second brain, wat andere Machines mogen vragen, werkcontacten opzoeken en delen wat er aan Help wordt gevraagd. Er wordt niets verwijderd en **Doe het** blijft zoals je het hebt ingesteld. Wat behouden is of uitgezet, staat met naam vermeld onder **Back-up**: **Houden** of **Terugzetten**.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar hem op een andere schijf en importeer hem om te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de huidige standaardinstellingen. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Al je geschiedenis blijft bewaard, net als bij Standaard. De beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een login met Google of Microsoft plus een code uit een authenticator-app.

Nieuw apparaat, passkey op je telefoon? Druk op **Gebruik je passkey**, kies je telefoon in het venster dat opent en scan de code. Daarna kun je een passkey toevoegen voor het nieuwe apparaat.

Geen telefoon bij de hand? Open **Geen telefoon bij de hand? Stuur me een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang, en alleen nadat je op dat apparaat bent ingelogd met Google of Microsoft. Je kunt maximaal 3 links per uur krijgen. Elke keer dat op deze manier een passkey wordt toegevoegd, krijg je een e-mail.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment ontkoppelen. Zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en heeft geen toegang tot je gegevens. Alleen het onderwerp van elke vraag wordt met het team van The Machine gedeeld, nooit je woorden. Zie [Hulp vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe alles is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [verwerkersovereenkomst](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
