---
title: Een to-do overdragen aan Claude Code of Codex
area: cards
summary: Stuur een to-do voor programmeerwerk naar Claude Code of Codex. Het resultaat verschijnt op de to-do.
covers: hand-to-agent
code: agent_jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: bc2ecc7591ba9489
---
## Een to-do overdragen

1. Open op de to-do **…**, kies **Overdragen…** en selecteer **Codex** of **Claude Code**. Alleen de tools die je hebt ingesteld, worden getoond.
2. Bekijk de samenvatting en wat de tool nodig heeft, voeg eventueel een notitie toe en kies **Overdragen**. Met **Volledige taak bekijken** zie je de volledige opdracht.

De to-do laat zien dat er aan wordt gewerkt en toont daarna het resultaat, met **Wat het deed** en **Wijzigingen tonen**. Met **Wijzigingen vragen** geef je aan wat er moet veranderen. Met **Overdragen…** onder **…** start je opnieuw. Met **Verbergen** verberg je het resultaat. Bij een vastgelopen to-do die je overdraagt, staat er **Bezig…** in plaats van **Vastgelopen** zolang de taak loopt.

Een taak verstuurt nooit iets namens jou. Als een publicatie- of implementatiestap aan jou wordt overgelaten, voert **Doe het** op de to-do die stap uit. Een antwoord dat de tool schrijft, blijft een concept dat je zelf verstuurt.

## In de Codex-app

- Met **Openen in Codex** open je de thread van de taak in de Codex-app zodra de taak klaar is.
- **Wijzigingen vragen** gaat verder in hetzelfde Codex-gesprek en de to-do volgt dat gesprek.
- Als de agent een concept herschrijft, kan hij ook een beschrijving bijwerken die niet meer klopt. Je leest en verstuurt het concept nog steeds zelf.
- Een taak stopt na 30 minuten zonder voortgang, of na 6 uur in totaal. Een herstart stopt de taak niet.

## Instellen

Ga naar **Instellingen** en open onder **Codex en Claude Code** de optie **Model**:

- **Codex**: kies waar de taak wordt uitgevoerd. Op je Machine of op je computer hoef je hier niets meer in te stellen. Met **Wijzigen** open je je installatiepagina.
- **Codex cloud**: vul de omgevings-ID uit Codex in en eventueel een **Branch** om mee te beginnen.
- **Claude Code**: voeg de link naar een Claude Code-sessie toe.

Claude stuurt het resultaat terug via de connector van The Machine. Voeg die eenmalig toe op claude.ai via Instellingen, Connectors en Add custom connector. Gebruik daarvoor het adres dat onder de sessie staat.

## Waar Codex wordt uitgevoerd

Kies dit op je installatiepagina van een gehoste Machine, onder **Altijd meer toevoegen**, **Codex**:

- **Op je Machine** (standaard): kies **Codex koppelen** en voer de code in die OpenAI toont. Codex gebruikt hetzelfde ChatGPT-abonnement als je model en taken worden uitgevoerd op je Machine. Je hebt geen terminal nodig. Als je met hetzelfde ChatGPT-account bent ingelogd, kan je Machine ook zien wanneer je gebruikslimiet wordt gereset en die resets gebruiken.
- **Andere manieren**, **Op mijn computer**: de taak wordt uitgevoerd op je eigen computer, met Codex dat daar is ingelogd. De verbinding is versleuteld en geldt alleen voor die computer. Installeer The Machine daar, koppel hem via je Accountpagina, voer `codex login` uit en laat The Machine draaien. Het resultaat verschijnt op de to-do. Als de computer uitstaat, wachten taken.
- **Andere manieren**, **Codex cloud**: de taak wordt uitgevoerd in de cloud van OpenAI. Kies **Codex koppelen**. Codex gebruikt hetzelfde ChatGPT-abonnement als je model en OpenAI vraagt om nog een code voor Codex. Vul daarna de Codex cloud-omgeving in bij Instellingen.

Je kunt ook inloggen via je dashboard: **Koppelingen**, **Code**, **Codex** en daarna **Code kopiëren en OpenAI openen**. Een zelfgehoste Machine voert diezelfde login zelf uit.

Op een gehoste Machine verschijnt **Codex en Claude Code** in Instellingen zodra GitHub of Codex is gekoppeld. Voor ontwikkelaars: de [handleiding voor agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
