---
title: Beveiliging en privacy
area: security
summary: Je eigen privé-Machine, e-mail die versleuteld wordt opgeslagen en niets dat zonder jouw akkoord wordt verstuurd. De korte versie, met links.
covers:
code: machine/message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link, Lost your authenticator app?, Remove authenticator app
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 3d4997d33addc7e1
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait voor jou in de EU-cloud en wordt nooit gedeeld. Of je draait hem op je eigen computer.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: je Machine leest en maakt concepten, jij bepaalt wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we trainen geen AI-modellen. Je provider werkt onder jouw account en de voorwaarden van die provider. Kies je voor Included AI, dan draait die op Microsoft Azure OpenAI. Verzoeken kunnen ook buiten de EU worden verwerkt.
- Inzichten voor het team, tenzij je dit uitschakelt: af en toe een paar algemene tips, niets persoonlijks, die worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je dit uitschakelt: als er iets misgaat, wordt het soort fout gedeeld en waar in de code die optrad. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken van een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails, nooit de inhoud ervan. Ook het tijdstip waarop je The Machine voor het laatst hebt gebruikt en waarop je voor het laatst een to-do hebt afgehandeld, hoe snel je dashboard opent (alleen laadtijden, op je telefoon of computer, in de app of browser) en hoe snel je Machine zelf werkt (een paar cijfers per dag: hoe vaak en hoe lang, en alleen bij benadering of er weinig of veel berichten zijn). Ook worden de namen doorgegeven van Instellingen die afwijken van de standaard, nooit wat je hebt getypt of gekozen. Bij een aan-uitknop geeft de naam aan welke stand is gekozen. We bewaren alleen de meest recente lijst.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups ervan met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: elke keer dat iemand van ons team het foutrapport of de logs van je gehoste Machine bekijkt. Fleet-eigenaren en -beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt versleuteld op je Machine voordat die wordt verzonden, en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, dus ongeveer 3 maanden. Ze worden verwijderd als je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: we bewaren de sleutel apart van de back-ups. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel die we ook bewaren. Die sleutel is verzegeld en staat nooit in de back-up.

Wil je zelf ook een sleutel bewaren? Gebruik dan **Een herstelsleutel maken** onder **Back-up** via **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je er je back-up en de berichten daarin mee openen, zonder ons.

Bij het herstellen van een gehoste Machine blijven ook gegevens verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgezet. Je Machine bewaart daarvan een kort overzicht zonder inhoud, naast de back-ups. Dat overzicht wordt toegepast voordat je Machine start.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkte herstelactie (die support kiest als het overzicht niet volledig kan worden gebruikt) of koppelingen die na een wijziging van de sleutel zijn verwijderd.

Back-ups zijn een vangnet, dus bewaar zelf een kopie van wat je niet kwijt wilt: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je zelf kiest. Wij bewaren geen kopie. Je krijgt een herstelsleutel één keer te zien: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder die sleutel kun je de back-up niet openen.

Als een back-up mislukt, bijvoorbeeld omdat de schijf niet is aangesloten, wordt het een paar uur later opnieuw geprobeerd. Als er na drie dagen nog geen back-up is gemaakt, krijg je één to-do met de naam **Je back-up moet worden gecontroleerd**, met de reden.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier tekens. Bestaande sleutels met negen groepen blijven werken.

Een herstel zet nooit terug wat je na de back-up hebt verwijderd of uitgezet. Als niet kan worden vastgesteld wat er sinds de back-up is veranderd, stopt het herstel, wordt uitgelegd waarom en verandert er niets. Als het herstel mislukt of halverwege wordt gestopt, wordt alles wat het heeft teruggezet weer teruggedraaid. Na een crash of stroomstoring krijg je een melding van het herstel: verplaats de gegevensmap en herstel daarna opnieuw.

Wil je toch herstellen, voeg dan `--restricted` toe. Wat nog betrouwbaar is, wordt toegepast, maar sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom staan gekoppelde AI's uit, wachten follow-ups en inzichten op jou en vraagt een Fleet met **Altijd** eerst om je akkoord (beknopte feiten gaan naar **Nooit**).

Ook alles wat namens jou wordt gedeeld, staat uit: delen met Team-Graph, het Network, werk in het tweede brein, wat andere Machines mogen opvragen, zakelijke contacten opzoeken en delen welke vragen aan Help worden gesteld. Er wordt niets verwijderd en Doe het blijft ingesteld zoals jij het hebt ingesteld. Onder **Back-up** staat per naam wat behouden is of uitgezet: voor elk onderdeel **Houden** of **Terugzetten**.

Je kunt ook **Alles** exporteren met een wachtwoordzin: bewaar de export op een andere schijf en importeer hem om je gegevens te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** gebruikt de huidige standaardinstellingen. **Voorzichtig** toont geen tekst in meldingen, slaat geen logins op en deelt minder. Je volledige geschiedenis blijft bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig instellen. Zie [Veiligheidsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of moet je inloggen met Google of Microsoft en een code uit een authenticator-app invoeren.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat wordt geopend en scan de code. Daarna kun je een passkey toevoegen voor het nieuwe apparaat.

Heb je je telefoon niet bij je? Open **Geen telefoon bij je? Stuur een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, is 15 minuten geldig en werkt alleen nadat je op dat apparaat met Google of Microsoft bent ingelogd. Je kunt maximaal 3 links per uur krijgen. Elke keer dat je op deze manier een passkey toevoegt, krijg je een e-mail.

Ben je je authenticator-app kwijt? Log in met Google of Microsoft. Open op de pagina waar om je code wordt gevraagd **Authenticator-app kwijt?** en druk op **Stuur me een link per e-mail**. De link werkt op dezelfde manier. Je oude authenticator-app blijft werken totdat je op je accountpagina onder **Beveiliging** op **Authenticator-app verwijderen** drukt.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en wat die kan versturen. Je kunt elke koppeling op elk moment verbreken. Zie [Koppelingen](connections.md).

## Hulp

Help draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag wordt met het team van The Machine gedeeld, nooit wat je schrijft. Zie [Help vragen](help-chat.md#what-the-team-sees).

## Meer informatie

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we problemen opsporen.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Bekijk het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
