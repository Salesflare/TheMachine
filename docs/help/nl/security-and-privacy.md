---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, e-mail versleuteld opgeslagen en niets verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 22b1bb1dad73d878
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait alleen voor jou in de EU-cloud en wordt nooit gedeeld. Je kunt hem ook op je eigen computer draaien.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: hij leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en diens voorwaarden.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe een paar algemene tips, niets persoonlijks, gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, het soort fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan (zoals geopende to-do's of verstuurde e-mails), nooit de inhoud ervan. Ook wordt bijgehouden hoe snel je dashboard opent (alleen laadtijden, op telefoon of computer, in de app of browser).
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt bijgehouden: elke keer dat iemand van ons team het rapport of de logboeken van je gehoste Machine bekijkt. Fleet-eigenaren en beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt versleuteld op je Machine voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, ongeveer 3 maanden dus. Ze worden verwijderd als je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: wij bewaren de sleutel, los van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel. Ook die sleutel bewaren we, verzegeld en nooit in de back-up.

Wil je ook zelf een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, zodat wij hem nooit zien. Vanaf die nacht kun je er zelf je back-up en de berichten erin mee openen, zonder ons.

Bij het herstellen van een gehoste Machine blijven ook de gegevens verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgeschakeld. Je Machine bewaart daar een kort overzicht van, zonder inhoud, naast de back-ups. Bij het herstellen wordt dit overzicht toegepast voordat je Machine start.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkt herstel (de keuze van support wanneer het overzicht niet volledig kan worden gebruikt) of Koppelingen die zijn verwijderd na een sleutelwijziging.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles** via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Schakel op je eigen computer **Back-up** in via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je kiest. Wij hebben geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Een herstel brengt nooit terug wat je na de back-up hebt verwijderd of uitgeschakeld. Als niet duidelijk is wat er na de back-up is veranderd, stopt het herstel, wordt uitgelegd waarom en verandert er niets. Als het mislukt of halverwege wordt gestopt, maakt het alle wijzigingen ongedaan. Na een crash of stroomstoring vertelt het herstel dat: verplaats de gegevensmap en probeer het herstel opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Wat nog betrouwbaar is, wordt toegepast. Er kunnen wel dingen terugkomen die je sindsdien hebt verwijderd. Daarom worden gekoppelde AI's uitgeschakeld, wachten vervolgacties en inzichten op jou en vraagt de **Altijd**-instelling van een Fleet eerst om jouw akkoord (korte feiten gaan naar **Nooit**).

Ook delen namens jou staat uit: delen met Team-Graph, de Network, werk in het second brain, wat andere Machines mogen opvragen, werkcontacten opzoeken en delen wat aan Help wordt gevraagd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Onder **Back-up** staat per naam wat is bewaard of uitgezet: **Houden** of **Terugzetten**.

Je kunt ook een export van **Alles** met een wachtwoordzin gebruiken: bewaar die op een andere schijf en importeer hem om de gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de instellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, bewaart geen logins en deelt minder. Je volledige geschiedenis blijft bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig instellen. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een login met Google of Microsoft plus een verificatiecode uit een authenticator-app.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment verbreken. Zie [Koppelingen](connections.md).

## Hulp

Help draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt naar het team van The Machine gestuurd, nooit je woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat ons personeel wel en niet kan zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [verwerkersvoorwaarden](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
