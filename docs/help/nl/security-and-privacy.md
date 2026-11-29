---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, e-mail versleuteld opgeslagen en niets verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 87c49f7da0fd43db
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Of je draait hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: hij leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en diens voorwaarden.
- Inzichten voor het team, tenzij je dit uitzet: af en toe een paar algemene tips, niets persoonlijks, die worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je dit uitzet: als er iets misgaat, bevatten ze het soort fout en de plek in de code. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruikstellers op een gehoste Machine: dagelijkse tellingen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails. De inhoud wordt nooit bijgehouden. Ook meten we hoe snel je dashboard opent, alleen laadtijden, op je telefoon of computer en in de app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt bijgehouden: elke keer dat ons team het rapport of de logs van je gehoste Machine bekijkt. Fleet-eigenaren en beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen. We bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel die we ook bewaren. Die sleutel is afgeschermd en staat nooit in de back-up.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles** via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Op je eigen computer wordt niets automatisch geback-upt en hebben we geen kopie. Je back-up is een export van **Alles** met een wachtwoordzin. Bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Een versleutelde nachtelijke back-up van je thuismap werkt ook: zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de instellingen van vandaag. Met **Voorzichtig** wordt er geen tekst in meldingen getoond, worden er geen logins opgeslagen en wordt er minder gedeeld. Je volledige geschiedenis blijft behouden, net als bij Standaard. De beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een login met Google of Microsoft plus een verificatiecode uit een authenticator-app.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en wat die kan versturen. Je kunt elke koppeling op elk moment loskoppelen: zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag gaat naar het team van The Machine, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe het is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we problemen opsporen.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Zie het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
