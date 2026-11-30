---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, versleutelde mail en niets wordt verstuurd zonder jouw toestemming. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6698377d777a5338
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en nooit gedeeld. Of je gebruikt hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw toestemming: je Machine leest en maakt concepten, jij beslist wat de deur uitgaat. Zie [Doe het](do-it.md).
- Niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en de voorwaarden van die provider.
- Inzichten voor het team, tenzij je ze uitschakelt: af en toe een paar algemene tips, niets persoonlijks, gecontroleerd voordat ze worden verstuurd. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je ze uitschakelt: als er iets misgaat, het type fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijks het aantal dingen dat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails, nooit de inhoud ervan. Ook wordt bijgehouden hoe snel je dashboard opent, alleen de laadtijden, op je telefoon of computer en in de app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups ervan met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt bijgehouden: elke keer dat ons team het rapport of de logboeken van je gehoste Machine leest. Eigenaren en beheerders van een Fleet zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat die wordt overgezet, en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: wij bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nog een keer versleuteld met een tweede sleutel die we ook bewaren. Die sleutel is verzegeld en staat nooit in de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** via **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je er je back-up en de berichten erin mee openen, zonder ons.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die jij kiest. Wij hebben geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Na een herstel worden instellingen die na de back-up zijn uitgeschakeld, niet opnieuw ingeschakeld. Als niet duidelijk is wat er na de back-up is veranderd, staan gekoppelde AI's uit, wachten follow-ups en inzichten op je, en vraagt **Altijd** van een Fleet je eerst om toestemming. Korte feiten gaan naar **Nooit**.

Ook alles wat namens jou wordt gedeeld, staat uit: delen met Team-Graph, Network, Work in the second brain, waar andere Machines naar mogen vragen, werkcontacten opzoeken en delen waarover Help wordt geraadpleegd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Onder **Back-up** zie je per onderdeel wat behouden bleef of werd uitgeschakeld: **Houden** of **Terugzetten**.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de huidige standaardinstellingen. **Voorzichtig** toont geen tekst in meldingen, bewaart geen logins en deelt minder. Al je geschiedenis blijft bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op **Voorzichtig** zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een login met Google of Microsoft plus een verificatiecode uit een authenticator-app.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en wat die kan versturen. Je kunt elke koppeling op elk moment ontkoppelen. Zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt met het team van The Machine gedeeld, nooit wat je schrijft. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer informatie

- [Beveiliging](/security): hoe die is opgebouwd, wat ons personeel wel en niet kan zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
