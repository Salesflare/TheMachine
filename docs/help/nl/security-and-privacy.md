---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, versleutelde mail en niets wordt verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 6d80872ee32156bc
---
## Kort gezegd

- Je eigen Machine: een gehoste Machine draait in de EU-cloud, alleen voor jou en wordt nooit gedeeld. Of draai hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: The Machine leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we hebben geen eigen AI. Je provider werkt onder jouw account en de voorwaarden van die provider.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe een paar algemene tips, niets persoonlijks, die worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, het soort fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruikstellingen op een gehoste Machine: dagelijkse tellingen van wat je hebt gedaan (zoals geopende to-do's of verstuurde e-mails), nooit de inhoud ervan. Ook wordt bijgehouden wanneer je The Machine en een to-do voor het laatst hebt gebruikt, en hoe snel je dashboard opent (alleen laadtijden, op telefoon of computer, in de app of browser).
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: telkens wanneer ons team het foutrapport of de logboeken van je gehoste Machine bekijkt. Fleet-eigenaren en -beheerders kunnen dit zien onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt versleuteld op je Machine voordat hij wordt verstuurd en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: we bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel. Ook die sleutel bewaren we, verzegeld en nooit in de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je zonder ons je back-up en de berichten daarin openen.

Bij het herstellen van een gehoste Machine blijven ook de gegevens verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgeschakeld. Je Machine bewaart naast de back-ups een kort overzicht daarvan, zonder inhoud. Bij het herstel wordt dit overzicht toegepast voordat je Machine start.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkt herstel (een keuze van support als het overzicht niet volledig kan worden gebruikt) of Koppelingen die zijn verwijderd na een wijziging van de sleutel.

Back-ups zijn een vangnet. Bewaar daarom zelf een kopie van wat je niet wilt kwijtraken: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je kiest. Wij bewaren geen kopie. Je ziet een herstelsleutel één keer: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kan de back-up niet worden geopend.

Nieuwe herstelsleutels hebben 14 groepen van vier tekens. Bestaande sleutels met negen groepen blijven werken.

Een herstel brengt nooit terug wat je na de back-up hebt verwijderd of uitgeschakeld. Als niet duidelijk is wat er na de back-up is veranderd, stopt het herstel, legt het uit waarom en verandert het niets. Als het herstel mislukt of halverwege wordt gestopt, maakt het alle aangebrachte wijzigingen ongedaan. Na een crash of stroomuitval laat het herstel dat weten: verplaats de gegevensmap en probeer het herstel daarna opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Wat nog betrouwbaar is, wordt toegepast, maar sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom worden gekoppelde AI's uitgeschakeld en wachten vervolgacties en inzichten op je. **Altijd** in een Fleet vraagt eerst om je akkoord (korte feiten vallen onder **Nooit**).

Ook delen staat uit: delen via Team-Graph, de Network, Werk in het tweede brein, wat andere Machines mogen vragen, werkcontacten opzoeken en delen waar Help naar wordt gevraagd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Onder **Back-up** staat per onderdeel wat behouden blijft of wordt teruggezet: **Houden** of **Terugzetten**.

Een export van **Alles** met een wachtwoordzin werkt ook: bewaar die op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de huidige standaardinstellingen. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Je volledige geschiedenis blijft bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een authenticatiecode gebruiken.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat wordt geopend en scan de code. Daarna kun je een passkey voor het nieuwe apparaat toevoegen.

Geen telefoon bij je? Open **Geen telefoon bij je? Stuur me een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang en alleen nadat je op dat apparaat bent ingelogd met Google of Microsoft. Je kunt maximaal 3 links per uur aanvragen. Telkens wanneer op deze manier een passkey wordt toegevoegd, ontvang je een e-mail.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment ontkoppelen. Zie [Koppelingen](connections.md).

## Hulp

Hulp draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt naar het team van The Machine gestuurd, nooit wat je schrijft. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe het is gebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
