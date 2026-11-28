---
title: Beveiligingsniveaus
area: security
summary: Met één schakelaar kies je Standaard of Voorzichtig voor je beveiligings- en privacyinstellingen. De beheerder van een Werk-Fleet kiest een niveau voor de Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 9e607c8503623763
---
## Twee niveaus

Open **Instellingen** en tik op **Beveiliging**.

- **Standaard**: de instellingen van vandaag. Er verandert niets.
- **Voorzichtig**: strenger, voor als je minder op je telefoon wilt zien en minder wilt bewaren.

Een niveau is een uitgangspunt. Pas je daarna een instelling aan, dan wordt het niveau **Aangepast**. Kies opnieuw een niveau om de instellingen terug te zetten.

## Wat Voorzichtig voor je verandert

- **Tekst in meldingen** staat uit: een melding zegt ‘Nieuwe to-do’ of ‘Klaargezet’, niet wat er in de to-do staat.
- **Aanbieden om logins op te slaan** staat uit. Opgeslagen logins blijven bewaard totdat je op **Alle opgeslagen logins vergeten** tikt.
- **Werkcontacten opzoeken**, **Aanbieden om inzichten te delen** en **Delen wat aan Help gevraagd wordt** staan uit.
- **Checken welke van mijn contacten een Machine hebben** en **Laat mensen die mijn e-mailadres hebben mij vinden** staan uit.
- **Details van Doe het behouden** staat uit: ze worden 30 dagen bewaard, niet totdat je ze verwijdert.
- **Wat andere Machines de mijne mogen vragen** staat op **Uit**: je kunt niet met andere Machines plannen. Zie [Vrienden en het Network](friends.md#scheduling-with-other-machines).
- In een gezin wordt eerst om je toestemming gevraagd voordat je beschikbaarheidsgegevens worden gedeeld. Met vrienden wordt de context van meetings geweigerd.

## Het niveau van een Werk-Fleet

De eigenaar of beheerder van de Fleet kiest het niveau via de Fleet-instellingen: open **Instellingen** › **Account** en tik op **Fleet**. Iedereen in de Fleet kan het zien. Als het niveau Voorzichtig is:

- Antwoorden aan teamgenoten wachten op je goedkeuring, zonder namen en alleen over mensen uit je werkaccounts.
- Introducties en overdrachten wachten ook op je goedkeuring.
- De Team-Graph deelt e-mailadressen van klanten, maar niet hun bijlagen.
- Meldingen voor werk-to-do's bevatten geen tekst.
- Werkcontacten worden niet opgezocht.
- Je Machine controleert je contacten niet op het Network en maakt je niet vindbaar via e-mail, tenzij je dat zelf hebt ingeschakeld.
- Iedereen moet elke 7 dagen opnieuw inloggen.
- Een uitnodigingslink werkt alleen voor het e-mailadres waarnaar die is verstuurd.

Leden kunnen strengere instellingen kiezen dan de Fleet, maar geen minder strenge. Hun eigen keuzes blijven bewaard en worden weer actief als de Fleet teruggaat naar Standaard.

## In beide niveaus hetzelfde

Er wordt niets verstuurd zonder je goedkeuring: je ziet elk concept en tikt op **Versturen**. Doe het en codeeragents werken hetzelfde. Inloggen vereist altijd een code van een authenticator of een passkey.
