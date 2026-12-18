---
title: Beveiligingsniveaus
area: security
summary: Met één schakelaar kies je Standaard of Voorzichtig. Zo stel je je beveiliging en privacy in. De beheerder van een Werk-Fleet kiest een niveau voor de Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: df722642c7fc2ef1
---
## Twee niveaus

Open **Instellingen** en daarna **Beveiliging**.

- **Standaard**: de standaardinstellingen van vandaag. Er verandert niets.
- **Voorzichtig**: strenger, voor als je minder op je telefoon wilt en minder wilt delen.

Een niveau is een uitgangspunt. Pas daarna een instelling aan en het niveau wordt **Aangepast**. Kies opnieuw een niveau om de instellingen terug te zetten.

## Wat Voorzichtig voor je verandert

- **Tekst in meldingen** uit: een melding zegt ‘Nieuwe to-do’ of ‘Klaar’, niet wat er in de to-do staat.
- **Aanbieden om logins op te slaan** uit. Sites waarop je bent ingelogd en die je hebt opgeslagen, blijven staan totdat je op **Alle opgeslagen logins vergeten** tikt.
- **Werkcontacten opzoeken**, **Aanbieden om inzichten te delen** en **Delen wat aan Help gevraagd wordt** uit.
- **Checken welke van mijn contacten een Machine hebben** en **Laat mensen die mijn e-mailadres hebben mij vinden** uit.
- **Wat andere Machines de mijne mogen vragen** ingesteld op **Uit**: er worden geen afspraken met andere Machines gepland. Zie [Vrienden en het Network](friends.md#scheduling-with-other-machines).
- In een gezin wordt eerst aan je gevraagd of je je beschikbaarheid wilt delen. Met vrienden wordt de context van meetings niet gedeeld.

Voorzichtig bewaart je geschiedenis net als Standaard: hoe je Machine zijn werk heeft gedaan, blijft bewaard totdat je verwijdert waar die geschiedenis over gaat. Die wordt op schijf op dezelfde manier beschermd.

## Het niveau van een Werk-Fleet

De eigenaar van de Fleet of een beheerder kiest het niveau bij de Fleet-instellingen: ga in **Instellingen** › **Account** naar **Fleet**. Iedereen in de Fleet ziet het. Als het niveau Voorzichtig is:

- Antwoorden aan teamgenoten wachten op je akkoord, zonder namen en alleen over mensen uit je werkaccounts.
- Introducties en overdrachten wachten ook op je akkoord.
- De Team-Graph deelt e-mailadressen van klanten, maar niet hun bijlagen.
- Meldingen voor werkgerelateerde to-do's bevatten geen tekst.
- Werkcontacten worden niet opgezocht.
- Je Machine checkt je contacten niet op het Network en maakt je niet vindbaar via je e-mailadres, tenzij je dat zelf hebt ingeschakeld.
- Iedereen moet elke 7 dagen opnieuw inloggen.
- Een uitnodigingslink werkt alleen voor het e-mailadres waarnaar die is verstuurd.

Leden kunnen strengere instellingen kiezen dan de Fleet, maar geen minder strenge. Hun eigen keuzes blijven bewaard en worden weer toegepast als de Fleet teruggaat naar Standaard.

## In beide niveaus hetzelfde

Er wordt niets verstuurd zonder je toestemming. **Doe het** en codeeragents werken hetzelfde. Inloggen vereist altijd een verificatiecode of een passkey.
