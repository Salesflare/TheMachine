---
title: Veiligheid en privacy
area: security
summary: Je eigen privé-Machine, e-mail versleuteld opgeslagen en niets verstuurd zonder jouw akkoord. De korte versie, met links.
covers:
code: message_seal.py, next_actions.py, SECURITY.md
site: Use your passkey, No phone with you? Get an email link, Email me a link
order: 1
keywords: private, privacy, data, gdpr, encrypted, who can see, safe, stored, keep
translated: 62cc22a181888392
---
## Kort samengevat

- Je eigen Machine: een gehoste Machine draait alleen voor jou in de EU-cloud en wordt nooit gedeeld. Je kunt hem ook op je eigen computer draaien.
- We lezen je e-mail niet: berichten worden versleuteld opgeslagen en onze supporttools kunnen ze niet openen.
- Er wordt niets verstuurd zonder jouw akkoord: The Machine leest en maakt concepten, jij beslist wat er wordt verstuurd. Zie [Doe het](do-it.md).
- Je gegevens worden niet gebruikt om AI te trainen: we trainen geen AI-modellen. Je provider werkt onder jouw account en de voorwaarden van die provider. Als je Inbegrepen AI kiest, draait die op Microsoft Azure OpenAI. Aanvragen kunnen ook buiten de EU worden verwerkt.
- Inzichten voor het team, tenzij je die uitschakelt: af en toe delen we een paar algemene tips, niets persoonlijks. Ze worden gecontroleerd voordat ze worden gedeeld. Zie [Inzichten delen](share-learnings.md).
- Foutrapporten, tenzij je die uitschakelt: als er iets misgaat, delen we het type fout en waar die in de code zit. Nooit je berichten, namen of adressen. Zie [Foutrapporten](error-reports.md).
- Gebruiksstatistieken op een gehoste Machine: dagelijkse aantallen van wat je hebt gedaan, zoals geopende to-do's of verstuurde e-mails. De inhoud daarvan wordt nooit bijgehouden. Ook worden het tijdstip waarop je The Machine voor het laatst hebt gebruikt, wanneer je voor het laatst een to-do hebt afgehandeld en hoe snel je dashboard wordt geopend bijgehouden. Dat zijn alleen laadtijden, per telefoon of computer, app of browser.
- Neem je gegevens mee of verwijder ze: exporteer alles via **Instellingen** › **Algemeen**, of verwijder je Machine en de back-ups ervan met één knop. Zie [Opzeggen of verwijderen](cancel-and-delete.md).
- Onze toegang wordt geregistreerd: telkens wanneer ons team het rapport of de logboeken van je gehoste Machine leest. Fleet-eigenaren en -beheerders zien dit onder **Activiteit**. Zie [Fleets](fleet.md).

## Back-ups

Een gehoste Machine maakt elke nacht een back-up van je gegevens. De back-up wordt op je Machine versleuteld voordat hij die verlaat en opgeslagen in Microsoft Azure in Nederland (EU). De laatste 7 dagelijkse, 4 wekelijkse en 3 maandelijkse back-ups worden bewaard, ongeveer 3 maanden dus. Ze worden verwijderd wanneer je Machine wordt verwijderd.

Kunnen we ze openen? Ja, om een defecte Machine te herstellen: de sleutel wordt los van de back-ups bewaard. De berichten in een back-up worden nogmaals versleuteld met een tweede sleutel, die ook door ons wordt bewaard, verzegeld is en nooit in de back-up staat.

Wil je zelf ook een sleutel bewaren? Gebruik **Een herstelsleutel maken** onder **Back-up** in **Instellingen** › **Algemeen** › **Exporteren**. De sleutel wordt op je Machine gemaakt en maar één keer getoond, dus wij zien hem nooit. Vanaf die nacht kun je er zelf je back-up en de berichten daarin mee openen.

Bij het herstellen van een gehoste Machine blijven ook de dingen verwijderd of uitgeschakeld die je na de back-up hebt verwijderd of uitgeschakeld. Je Machine bewaart hiervan een kort overzicht, zonder inhoud, naast de back-ups. Bij het herstellen wordt dit overzicht toegepast voordat je Machine start.

Dat overzicht bevat niet de laatste 30 minuten voordat een server verloren ging, een beperkte herstelbewerking (die support kiest wanneer het overzicht niet volledig kan worden toegepast) of Koppelingen die na een sleutelwijziging zijn verwijderd.

Back-ups zijn een vangnet, dus bewaar zelf een kopie van wat je niet kwijt wilt: **Alles**, via **Instellingen** › **Algemeen** › **Exporteren**. Zie [Overzetten naar een andere computer](moving.md).

Zet op je eigen computer **Back-up** aan via **Instellingen** › **Algemeen** › **Exporteren**. Elke nacht wordt een versleutelde kopie opgeslagen op een andere schijf of server die je kiest. Wij bewaren geen kopie. Je krijgt de herstelsleutel één keer te zien: print hem uit of bewaar hem ergens anders dan op deze computer. Zonder de sleutel kun je de back-up niet openen.

Als een back-up mislukt, bijvoorbeeld omdat de schijf niet is aangesloten, wordt het een paar uur later opnieuw geprobeerd. Na drie dagen zonder back-up krijg je één to-do met de naam **Je back-up moet worden gecontroleerd**, met de reden erbij.

Nieuwe herstelsleutels bestaan uit 14 groepen van vier tekens. Bestaande sleutels met negen groepen blijven werken.

Bij het herstellen worden dingen die je na de back-up hebt verwijderd of uitgeschakeld nooit teruggezet. Als niet duidelijk is wat er sinds de back-up is veranderd, stopt het herstel, wordt uitgelegd waarom en verandert er niets. Als het mislukt of halverwege wordt gestopt, wordt alles teruggedraaid wat al was hersteld. Na een crash of stroomuitval krijg je hiervan een melding: zet de gegevensmap apart en start het herstel opnieuw.

Wil je toch herstellen? Voeg `--restricted` toe. Alles wat nog betrouwbaar is, wordt toegepast. Sommige dingen die je sindsdien hebt verwijderd, kunnen terugkomen. Daarom worden verbonden AI's uitgeschakeld, wachten opvolgacties en inzichten op jou en vraagt een Fleet met **Altijd** eerst jouw toestemming (korte feiten gaan naar **Nooit**).

Ook delen namens jou staat uit: delen met Team-Graph, de Network, werken in het tweede brein, wat andere Machines mogen opvragen, werkcontacten opzoeken en delen waar Help naar wordt gevraagd. Er wordt niets verwijderd en Doe het blijft zoals je het hebt ingesteld. Wat is bewaard of uitgeschakeld, staat op naam onder **Back-up**, met **Houden** of **Terugzetten** ernaast.

Je kunt ook een export van **Alles** met een wachtwoordzin gebruiken: bewaar die op een andere schijf en importeer hem om te herstellen. Zie [Aan de slag](https://github.com/Salesflare/TheMachine/blob/main/docs/getting-started.md#later).

## Beveiligingsniveaus

**Standaard** behoudt de instellingen van vandaag. **Voorzichtig** toont geen tekst in meldingen, bewaart geen logins en deelt minder. Al je geschiedenis blijft bewaard, net als bij Standaard. Een beheerder van een Werk-Fleet kan de Fleet op Voorzichtig zetten. Zie [Beveiligingsniveaus](security-levels.md).

## Inloggen

Voor een gehost dashboard heb je een passkey nodig, of een login met Google of Microsoft plus een verificatiecode uit een authenticator-app.

Nieuw apparaat en staat je passkey op je telefoon? Druk op **Je passkey gebruiken**, kies je telefoon in het venster dat wordt geopend en scan de code. Daarna kun je een passkey voor het nieuwe apparaat toevoegen.

Geen telefoon bij de hand? Open **Geen telefoon bij de hand? Stuur een link per e-mail** en druk op **Stuur me een link per e-mail**. Open de link op het nieuwe apparaat om daar een passkey toe te voegen. De link werkt één keer, 15 minuten lang en alleen nadat je op dat apparaat met Google of Microsoft bent ingelogd. Je kunt maximaal 3 links per uur krijgen. Elke keer dat op deze manier een passkey wordt toegevoegd, krijg je een e-mail.

## Koppelingen

In het artikel over elke koppeling staat wat die leest en kan versturen. Je kunt elke koppeling op elk moment loskoppelen. Zie [Koppelingen](connections.md).

## Help

Help draait op je eigen Machine en kan je gegevens niet zien. Alleen het onderwerp van elke vraag gaat naar het team van The Machine, nooit wat je zelf schrijft. Zie [Hulp vragen](help-chat.md#what-the-team-sees).

## Meer

- [Beveiliging](/security): hoe de beveiliging is opgebouwd, wat onze medewerkers wel en niet kunnen zien en hoe we naar problemen zoeken.
- [Privacyverklaring](/privacy) en [voorwaarden voor gegevensverwerking](/dpa).
- Een beveiligingsprobleem gevonden? Zie het [beveiligingsbeleid](https://github.com/Salesflare/TheMachine/blob/main/SECURITY.md).
