---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, e-mail die versleuteld wordt opgeslagen en niets dat zonder jouw akkoord wordt verstuurd. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 10533321a0215d3b
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Je kunt hem ook op je eigen computer draaien.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: je Machine leest en maakt concepten, maar jij beslist wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en volgens de voorwaarden van die provider.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe een paar algemene tips, niets persoonlijks. Ze worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, delen we het soort fout en waar die in de code optrad. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails. Nooit de inhoud ervan. Ook meten we hoe snel je dashboard opent, alleen de laadtijd, op je telefoon of computer en in de app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: elke keer dat ons team het rapport of de logboeken van je gehoste Machine bekijkt. Eigenaren en beheerders van een Fleet zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: wij bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nog eens versleuteld met een tweede sleutel. Ook die sleutel bewaren we, verzegeld, en die staat nooit in de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** via **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, zodat wij hem nooit zien. Vanaf die nacht kun je er je back-up en de berichten daarin mee openen, zonder ons.

Als je een gehoste Machine herstelt, blijven ook de dingen verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgeschakeld. Je Machine bewaart daar een kort overzicht van, zonder inhoud, naast de back-ups. Bij het herstellen wordt dat overzicht toegepast voordat je Machine start.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkt herstel (een keuze van support wanneer het overzicht niet volledig kan worden toegepast) of Koppelingen die na een wijziging van de sleutel zijn verwijderd.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet kwijt wilt: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Verplaatsen naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt er een versleutelde kopie opgeslagen op een andere schijf of server die jij kiest. Wij bewaren geen kopie. Je ziet een herstelsleutel maar één keer. Print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kun je de back-up niet openen.

Bij een herstel worden dingen die je na de back-up hebt verwijderd of uitgeschakeld nooit teruggezet. Als niet kan worden vastgesteld wat er sinds de back-up is veranderd, stopt het herstel. Je krijgt te zien waarom en er wordt niets gewijzigd. Als het herstel mislukt of halverwege wordt gestopt, worden alle wijzigingen die het heeft aangebracht teruggedraaid. Na een crash of stroomstoring vertelt het herstel dat ook: verplaats de gegevensmap en probeer het herstel daarna opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Alles wat nog betrouwbaar is, wordt toegepast. Sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom worden gekoppelde AI's uitgeschakeld, blijven vervolgacties en inzichten op je wachten en vraagt een Fleet met **Altijd** je eerst om toestemming. Korte feiten komen bij **Nooit** terecht.

Ook delen voor jou staat uit: delen met de Team-Graph, de Network, werken in het tweede brein, wat andere Machines kunnen opvragen, werkcontacten opzoeken en delen welke vragen aan Hulp zijn gesteld. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Per item staat onder **Back-up** wat is bewaard of uitgeschakeld: **Houden** of **Terugzetten**.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar die op een andere schijf en importeer hem om te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de instellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Net als Standaard bewaart deze instelling wel je volledige geschiedenis. Een beheerder van een Werk-Fleet kan de Fleet op **Voorzichtig** zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een code uit een authenticator-app invoeren.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Passkey gebruiken**, kies je telefoon in het venster dat opent en scan de code. Daarna kun je een passkey voor het nieuwe apparaat toevoegen.

Geen telefoon bij je? Open **Geen telefoon bij je? Stuur me een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang, en alleen nadat je op dat apparaat bent ingelogd met Google of Microsoft. Je kunt er maximaal 3 per uur krijgen. Elke keer dat je op deze manier een passkey toevoegt, ontvang je een e-mail.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment loskoppelen. Zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt naar het team van The Machine gestuurd, nooit je eigen woorden. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe het is gebouwd, wat ons team wel en niet kan zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
