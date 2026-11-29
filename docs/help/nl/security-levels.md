---
title: Beveiligingsniveaus
area: security
summary: Eén schakelaar bepaalt je beveiligings- en privacyinstellingen: **Standaard** of **Voorzichtig**. De beheerder van een Werk-Fleet kiest een niveau voor de Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, fleet.py
order: 2
translated: 6b5ff7d5803b6c7b
---
## Twee niveaus

Open **Instellingen** en daarna **Beveiliging**.

- **Standaard**: de huidige standaardinstellingen. Er verandert niets.
- **Voorzichtig**: strenger, voor als je minder op je telefoon wilt en minder wilt delen.

Een niveau is een startpunt. Pas je daarna een instelling aan, dan wordt het niveau **Aangepast**. Kies opnieuw een niveau om de instellingen te herstellen.

## Wat Voorzichtig voor je verandert

- **Tekst in meldingen** uit: een melding zegt ‘Nieuwe to-do’ of ‘Klaargezet’, niet wat er in de to-do staat.
- **Aanbieden om logins op te slaan** uit. Sites waarbij je bent ingelogd en die je hebt opgeslagen, blijven bewaard totdat je op **Alle opgeslagen logins vergeten** tikt.
- **Werkcontacten opzoeken**, **Aanbieden om inzichten te delen** en **Delen wat aan Help gevraagd wordt** uit.
- **Checken welke van mijn contacten een Machine hebben** en **Laat mensen die mijn e-mailadres hebben mij vinden** uit.
- **Wat andere Machines de mijne mogen vragen** staat op **Uit**: je kunt niet met andere Machines plannen. Zie [Vrienden en het Network](friends.md#scheduling-with-other-machines).
- In een gezin wordt eerst om je toestemming gevraagd voor je vrije en bezette tijden. Met vrienden wordt de context van meetings geweigerd.

Voorzichtig bewaart je geschiedenis net als Standaard: hoe je Machine zijn werk heeft gedaan, blijft bewaard totdat je verwijdert waar die informatie over gaat. De gegevens worden op dezelfde manier beveiligd op schijf.

## Het niveau van een Werk-Fleet

De eigenaar of een beheerder van de Fleet kiest het niveau bij de Fleet-instellingen: open **Instellingen** › **Account** en tik op **Fleet**. Iedereen in de Fleet ziet het. Als het niveau Voorzichtig is:

- Antwoorden aan teamgenoten wachten op jouw goedkeuring, bevatten geen namen en gaan alleen over mensen uit je werkaccounts.
- Ook introducties en overdrachten wachten op jouw goedkeuring.
- De Team-Graph deelt e-mails van klanten zonder bijlagen.
- Meldingen voor werkgerelateerde to-do's bevatten geen tekst.
- Werkcontacten worden niet opgezocht.
- Je Machine controleert je contacten niet op het Network en maakt je niet vindbaar via e-mail, tenzij je dat zelf hebt ingeschakeld.
- Iedereen moet elke 7 dagen opnieuw inloggen.
- Een uitnodigingslink werkt alleen voor het e-mailadres waarnaar die is verstuurd.

Leden kunnen strengere instellingen kiezen dan de Fleet, maar geen minder strenge. Hun eigen instellingen blijven bewaard en worden weer van kracht als de Fleet teruggaat naar Standaard.

## Hetzelfde voor beide

Er wordt niets verstuurd zonder jouw toestemming: je ziet elk concept en drukt op **Versturen**. **Doe het** en codeeragenten werken hetzelfde. Voor een login heb je altijd een code van een authenticatie-app of een passkey nodig.
