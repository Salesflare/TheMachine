---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, e-mail versleuteld opgeslagen en niets wordt verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: d9b5b42e4b951fdb
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait alleen voor jou in de EU-cloud en wordt nooit gedeeld. Of je draait hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: je Machine leest en maakt concepten, jij beslist wat er uitgaat. Zie [Doe het](do-it.md).
- Niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt via jouw account en volgens de voorwaarden van die provider.
- Inzichten voor het team, tenzij je dit uitschakelt: af en toe een paar algemene tips, niets persoonlijks, gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je dit uitschakelt: als er iets misgaat, delen we het soort fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksaantallen op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails. De inhoud wordt nooit gedeeld. Ook meten we hoe snel je dashboard wordt geopend, alleen de laadtijd en of je een telefoon of computer, app of browser gebruikt.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen** of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: elke keer dat ons team het rapport of de logs van je gehoste Machine bekijkt. Eigenaren en beheerders van Fleet zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Van een gehoste Machine wordt elke nacht een back-up van je gegevens gemaakt. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: we bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel die ook bij ons ligt, verzegeld is en nooit in de back-up staat.

Wil je ook zelf een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je zonder ons je back-up en de berichten erin openen.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet wilt kwijtraken: **Alles** via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt er een versleutelde kopie opgeslagen op een andere schijf of server die jij kiest. Wij bewaren geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem buiten deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** gebruikt de standaardinstellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Al je geschiedenis blijft bewaard, net als bij Standaard. De beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een Google- of Microsoft-login plus een code uit een authenticator-app.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment ontkoppelen. Zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag gaat naar het team van The Machine, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
