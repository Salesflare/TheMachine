---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, mail die versleuteld wordt opgeslagen en niets wordt verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 05bbc8a2f16d036d
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en nooit gedeeld. Of gebruik je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: hij leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en de voorwaarden van die provider.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe delen we een paar algemene tips, niets persoonlijks, en we controleren ze voordat ze worden verstuurd. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, delen we het type fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails, nooit de inhoud ervan. Ook meten we hoe snel je dashboard opent, alleen de laadtijd, op je telefoon of computer en in de app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt bijgehouden: elke keer dat iemand uit ons team het rapport of de logboeken van je gehoste Machine bekijkt. Fleet-eigenaren en beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Van een gehoste Machine maken we elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). We bewaren de laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: wij bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nog eens versleuteld met een tweede sleutel. Ook die bewaren we, verzegeld en buiten de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, zodat wij hem nooit zien. Vanaf die nacht kun je zonder ons je back-up en de berichten erin openen.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles**, in **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je zelf kiest. Wij bewaren geen kopie. Je krijgt één keer een herstelsleutel te zien: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Een herstel zet niet terug wat na de back-up is uitgeschakeld. Onder **Back-up** staat per onderdeel wat de back-up heeft bewaard, met de naam erbij. Kies voor elk onderdeel **Houden** of **Terugzetten**.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar die op een andere schijf en importeer hem om alles te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de standaardinstellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Al je geschiedenis blijft behouden, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een verificatiecode uit een authenticator-app invoeren.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en wat die kan versturen. Je kunt op elk moment de verbinding verbreken. Zie [Koppelingen](connections.md).

## Hulp

Hulp werkt op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt gedeeld met het team van The Machine, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we problemen opsporen.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem ontdekt? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
