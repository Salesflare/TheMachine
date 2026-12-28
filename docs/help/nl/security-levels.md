---
title: Veiligheidsniveaus
area: security
summary: Met één schakelaar kies je Standaard of Voorzichtig voor je beveiligings- en privacyinstellingen. De beheerder van een Werk-Fleet kiest een niveau voor de Fleet.
covers: settings:security
code: machine/security_levels.py, dashboard.html, machine/fleet/core.py
order: 2
translated: a5ed90dccee60108
---
## Twee niveaus

Open **Instellingen** en ga naar **Beveiliging**.

- **Standaard**: de instellingen van vandaag. Er verandert niets.
- **Voorzichtig**: strenger, voor als je minder op je telefoon wilt en minder wilt delen.

Een niveau is alleen een uitgangspunt. Pas daarna een instelling aan en het niveau wordt **Aangepast**. Kies opnieuw een niveau om de instellingen terug te zetten. Standaard schakelt inzichten of Help-onderwerpen voor het team van The Machine nooit weer in. Dat doe je alleen zelf met **Help The Machine verbeteren**.

## Wat Voorzichtig voor je verandert

- **Tekst in meldingen** staat uit: een melding zegt ‘Nieuwe to-do’ of ‘Klaargezet’, niet wat er in de to-do staat.
- **Aanbieden om logins op te slaan** staat uit. Je opgeslagen logins voor websites blijven bewaard totdat je op **Alle opgeslagen logins vergeten** tikt.
- **Werkcontacten opzoeken** staat uit. Er worden ook geen inzichten of Help-onderwerpen gedeeld met het team van The Machine.
- **Checken welke van mijn contacten een Machine hebben** en **Laat mensen die mijn e-mailadres hebben mij vinden** staan uit.
- **Wat andere Machines de mijne mogen vragen** staat op **Uit**: je kunt niet met andere Machines plannen. Lees meer in [Vrienden en het Network](friends.md#scheduling-with-other-machines).
- Binnen een Family vraagt de Machine eerst toestemming om je beschikbaarheid te delen. Met vrienden wordt de meetingcontext niet gedeeld.

Voorzichtig bewaart je geschiedenis net als Standaard: hoe je Machine zijn werk heeft gedaan, blijft bewaard totdat je verwijdert waar die geschiedenis over gaat. De gegevens zijn op dezelfde manier beveiligd op schijf.

## Het niveau van een Werk-Fleet

De eigenaar of een beheerder van de Fleet kiest het niveau bij de Fleetinstellingen: ga naar **Instellingen** › **Account** en tik op **Fleet**. Iedereen in de Fleet ziet het niveau. Als het op Voorzichtig staat:

- Antwoorden aan teamgenoten wachten op je goedkeuring en bevatten geen namen. Ze gaan alleen over mensen uit je werkaccounts.
- Introducties en overdrachten wachten ook op je goedkeuring.
- De Team-Graph deelt e-mailberichten van klanten, maar niet hun bijlagen.
- Meldingen voor werk-to-do's bevatten geen tekst.
- Werkcontacten worden niet opgezocht.
- Je Machine checkt je contacten op het Network niet en maakt je niet vindbaar via e-mail, tenzij je dat zelf hebt ingeschakeld.
- Iedereen moet elke 7 dagen opnieuw inloggen.
- Een uitnodigingslink werkt alleen voor het e-mailadres waarnaar die is verstuurd.

Leden kunnen strengere instellingen kiezen dan de Fleet, maar geen minder strenge. Hun eigen keuzes blijven bewaard en worden weer van kracht als de Fleet teruggaat naar Standaard.

## Hetzelfde voor beide niveaus

Er wordt niets gedeeld zonder je goedkeuring. Met **Doe het** en codeeragents werkt alles hetzelfde. Inloggen vereist altijd een code uit een authenticator-app of een passkey.
