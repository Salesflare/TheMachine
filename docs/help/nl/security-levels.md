---
title: Beveiligingsniveaus
area: security
summary: Met één schakelaar kies je Standaard of Voorzichtig voor je beveiligings- en privacyinstellingen. De beheerder van een Werk-Fleet kiest de instelling voor de Fleet.
covers: settings:security
code: security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: 6010c104c76304f6
---
## Twee niveaus

Open **Instellingen** en daarna **Beveiliging**.

- **Standaard**: de huidige standaardinstellingen. Er verandert niets.
- **Voorzichtig**: strenger, voor als je minder informatie op je telefoon wilt en minder wilt delen.

Een niveau is een beginpunt. Pas je daarna een instelling aan, dan wordt het niveau **Aangepast**. Kies opnieuw een niveau om alle instellingen terug te zetten.

## Wat Voorzichtig voor je verandert

- **Tekst in meldingen** staat uit: een melding zegt ‘Nieuwe to-do’ of ‘Klaargezet’, niet wat er in de to-do staat.
- **Aanbieden om logins op te slaan** staat uit. Sites waarbij je bent ingelogd en die je hebt opgeslagen, blijven bewaard totdat je op **Alle opgeslagen logins vergeten** tikt.
- **Werkcontacten opzoeken**, **Aanbieden om inzichten te delen** en **Delen wat aan Help gevraagd wordt** staan uit.
- **Checken welke van mijn contacten een Machine hebben** en **Laat mensen die mijn e-mailadres hebben mij vinden** staan uit.
- **Wat andere Machines de mijne mogen vragen** staat op **Uit**: er kan niet met andere Machines worden gepland. Zie [Vrienden en het Network](friends.md#scheduling-with-other-machines).
- In een gezin wordt eerst aan je gevraagd of je beschikbaarheidsgegevens mag delen. Met vrienden wordt de context van een meeting niet gedeeld.

Voorzichtig bewaart je geschiedenis net als Standaard: hoe je Machine zijn werk heeft gedaan, blijft bewaard totdat je verwijdert waar die informatie over gaat. De gegevens worden op dezelfde manier beschermd op schijf.

## Het niveau van een Werk-Fleet

De eigenaar of een beheerder van de Fleet kiest het niveau bij de Fleet-instellingen: ga naar **Instellingen** › **Account** en tik op **Fleet**. Iedereen in de Fleet ziet het. Als het niveau Voorzichtig is:

- Antwoorden aan teamgenoten wachten op je goedkeuring, zonder namen en alleen over mensen uit je werkaccounts.
- Ook voor introducties en overdrachten is eerst jouw goedkeuring nodig.
- De Team-Graph deelt e-mails van klanten, maar niet de bijlagen.
- Meldingen voor werkgerelateerde to-do's bevatten geen tekst.
- Werkcontacten worden niet opgezocht.
- Je Machine checkt je contacten niet op het Network en zorgt er niet voor dat mensen je via e-mail kunnen vinden, tenzij je dat zelf hebt ingeschakeld.
- Iedereen moet elke 7 dagen opnieuw inloggen.
- Een uitnodigingslink werkt alleen voor het e-mailadres waarnaar die is verstuurd.

Leden kunnen strengere instellingen kiezen dan de Fleet, maar niet minder strenge. Hun eigen keuzes blijven bewaard en worden weer toegepast als de Fleet teruggaat naar Standaard.

## Hetzelfde voor beide

Er wordt niets gedeeld zonder jouw goedkeuring. Doe het en codeerassistenten werken hetzelfde. Voor inloggen is altijd een verificatiecode van een authenticator of een passkey nodig.
