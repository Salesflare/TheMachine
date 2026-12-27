---
title: Overdragen aan Claude Code of Codex
area: cards
summary: Stuur een to-do voor programmeerwerk naar Claude Code of Codex. Het resultaat verschijnt op de to-do.
covers: hand-to-agent
code: machine/agents/jobs.py, machine/agents/remote.py, dashboard.html
site: Connect Codex, Add more any time, On your Machine, Other ways, On my computer
order: 5
translated: 2eca25792460cc5d
---
## Een to-do overdragen

1. Open op de to-do **…**, kies **Overdragen…** en selecteer **Codex** of **Claude Code**. Alleen de tools die je hebt ingesteld, worden weergegeven.
2. Bekijk de samenvatting en wat de tool meekrijgt, voeg eventueel een notitie toe en kies **Overdragen**. Met **Volledige taak bekijken** zie je de hele opdracht.

De to-do laat zien dat de taak bezig is en toont daarna het resultaat, met **Wat het deed** en **Wijzigingen tonen**. Met **Wijzigingen vragen** geef je door wat er moet veranderen. Met **Overdragen…** in **…** begin je opnieuw. **Verbergen** haalt het resultaat uit beeld. Een vastgelopen to-do die je overdraagt, toont **Bezig…** in plaats van **Vastgelopen** zolang de taak loopt.

Een taak verstuurt nooit iets namens jou. Wanneer een taak een publicatie- of implementatiestap aan jou overlaat, voert **Doe het** op de to-do die stap uit. Een geschreven antwoord blijft een concept dat je zelf verstuurt.

## In de Codex-app

- **Openen in Codex** opent de thread van de taak in de Codex-app zodra de taak klaar is.
- **Wijzigingen vragen** gaat verder in hetzelfde Codex-gesprek en de to-do volgt dat gesprek.
- Als de agent een concept herschrijft, kan hij ook een beschrijving bijwerken die daardoor niet meer klopt. Je leest en verstuurt het concept nog steeds zelf.
- Een taak stopt na 30 minuten zonder voortgang, of na in totaal 6 uur. Opnieuw starten stopt de taak niet.

## Instellen

Ga in **Instellingen** naar **Model**, onder **Codex en Claude Code**:

- **Codex**: waar de taak wordt uitgevoerd. Op je Machine of je computer hoef je hier niets meer in te stellen; **Wijzigen** opent je installatiepagina.
- **Codex cloud**: de omgevings-ID uit Codex en eventueel een **Branch** om mee te beginnen.
- **Claude Code**: de link naar een Claude Code-sessie.

Claude stuurt het resultaat terug via de The Machine-connector. Voeg die eenmalig toe in claude.ai via Instellingen, Connectors en Aangepaste connector toevoegen, met het adres dat onder de sessie staat.

## Waar Codex wordt uitgevoerd

Kies dit op een gehoste Machine op je installatiepagina, onder **Altijd meer toevoegen**, **Codex**:

- **Op je Machine** (de standaardinstelling): kies **Codex koppelen** en voer de code in die je van OpenAI krijgt. Dit gebruikt hetzelfde ChatGPT-abonnement als je model en taken worden uitgevoerd op je Machine. Je hebt geen terminal nodig. Als je bent ingelogd met hetzelfde ChatGPT-account, kan je Machine ook zien wanneer je gebruikslimiet wordt gereset en die reset benutten.
- **Andere manieren**, **Op mijn computer**: de taak wordt uitgevoerd op je eigen computer, met Codex dat daar is ingelogd. De verbinding is versleuteld en werkt alleen voor die computer. Installeer The Machine daar, koppel hem via je Accountpagina, voer `codex login` uit en laat The Machine draaien. Het resultaat verschijnt op de to-do. Als de computer uitstaat, wachten taken.
- **Andere manieren**, **Codex cloud**: de taak wordt uitgevoerd in de cloud van OpenAI. Kies **Codex koppelen**. Dit gebruikt hetzelfde ChatGPT-abonnement als je model. OpenAI vraagt je daarna om nog een code voor Codex. Voer vervolgens de Codex cloud-omgeving in bij Instellingen.

Je kunt ook inloggen via je dashboard: **Koppelingen**, **Code**, **Codex** en **Code kopiëren en OpenAI openen**. Een zelfgehoste Machine voert diezelfde login zelf uit.

Op een gehoste Machine wordt **Codex en Claude Code** weergegeven in Instellingen zodra GitHub of Codex is gekoppeld. Voor ontwikkelaars: de [handleiding voor agents](https://github.com/Salesflare/TheMachine/blob/main/docs/agents.md).
