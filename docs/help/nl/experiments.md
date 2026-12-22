---
title: Experimenten
area: cards
summary: Test wat ervoor zorgt dat je vaker wordt genoemd in AI-antwoorden. The Machine vindt de onderwerpen en schrijft de pagina’s. Jij start elke test en hoort eerlijk wat die heeft opgeleverd.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 93c57416947f94d6
---
Een doel kan experimenten uitvoeren: kleine tests om te zien wat eraan bijdraagt. Dat werkt nu voor één soort doel: vaker genoemd worden in antwoorden van AI-assistenten zoals ChatGPT, met [Rankshift](rankshift.md) of [Trakkr](trakkr.md) gekoppeld.

Experimenten worden eerst op een paar Machines getest, dus misschien zie je ze nog niet.

## Inschakelen

Ga naar **Geleerd**, open **Doelen**, druk bij een doel op **Bewerken**, vink **Experimenten uitvoeren** aan en sla op. Met **AI die hij kan gebruiken** stel je in hoeveel AI hij elke week mag gebruiken: **Een beetje**, **Normaal** of **Veel**.

Ongeveer één keer per week bekijkt hij je cijfers voor onderwerpen waarbij concurrenten wel worden genoemd en jij bijna niet. Als een test je iets kan leren, verschijnt er een to-do met de pagina’s die hij heeft geschreven, uitsluitend op basis van wat er op je eigen website staat.

## Een test starten

In de to-do staat de hele test: wat er verandert, wat hij heeft gezien en hoe het resultaat wordt beoordeeld. Welke onderwerpen een pagina krijgen, wordt door loting bepaald. De andere onderwerpen blijven zoals ze zijn, zodat je ze kunt vergelijken.

1. Open elke pagina, druk op **Kopiëren** en plak die op je website. De koppen en vetgedrukte tekst worden meegekopieerd.
2. Druk op **Staat live**. Daarmee start alleen de meting. The Machine publiceert de pagina’s niet voor je.

## Als je website op GitHub staat

Als GitHub is gekoppeld en Claude je AI is op je eigen Linux-computer, vraagt **Bewerken** bij het doel ook om je **GitHub-repository van de website**. Nieuwe tests leveren dan een wijziging voor de code van je website op, klaar om samen te voegen.

Alleen paginabestanden kunnen veranderen, zoals tekst, stijlen en templates. Pakketten, scripts en instellingen veranderen nooit. Bestanden met sleutels worden niet gelezen.

**Code voor** in de to-do toont elke regel. Met **Samenvoegen en starten** maak je een pull request met precies die code. Die wordt samengevoegd zodra alle controles slagen, als je repository dat toestaat. Als er een review nodig is, wacht de wijziging daarop. Gebruikt je repository een merge queue, dan moet je het pull request zelf samenvoegen. Mislukt een controle, dan wordt er niets samengevoegd en legt een to-do uit waarom.

De code wordt gebaseerd op de nieuwste versie van je website. Is een van dezelfde bestanden sindsdien gewijzigd, hernoemd of verwijderd, dan wordt er niets samengevoegd en verschijnt er een nieuw voorstel. In het zeldzame geval dat dit precies tijdens het samenvoegen gebeurt, vertelt een to-do dat en wordt er niets gemeten.

Door het samenvoegen wordt de wijziging ook gepubliceerd, als je repository dat doet. De meting start zodra GitHub aangeeft dat je website is bijgewerkt, of wanneer je op **Staat live** drukt.

## Een voorstel overslaan

Met **Ander voorstel** sla je dit voorstel over en krijg je een ander. Met **Niet nodig** sla je het definitief over: dezelfde test komt pas terug als het doel of de cijfers echt veranderen. Een voorstel dat je laat staan, verdwijnt na twee weken.

Elke test die je start, verschijnt in [Activiteit](activity.md) en levert een melding op. Zo zie je het als er een test is gestart die jij niet hebt gestart.

## Het resultaat

Na zes weken laat een to-do weten of de test heeft gewerkt, niet heeft geholpen of geen uitsluitsel geeft. De eerste twee weken tellen niet mee, omdat een pagina eerst gevonden moet worden. De test stopt eerder als het aantal onderwerpen met een nieuwe pagina duidelijk daalt. **Wat ik heb geleerd** bij het doel bewaart elk resultaat. Het volgende voorstel bouwt daarop voort.

Bij weinig onderwerpen kan The Machine een kleinere test voorstellen. Die kan laten zien dat je onderwerpen meer zijn gestegen dan de andere, maar niet dat de pagina’s daarvan de oorzaak zijn.

## Als er geen test is

Bij het doel staat waarom: er is niets gekoppeld dat dit meet, er is te weinig geschiedenis, je volgt te weinig vragen of The Machine weet niet wat de website van je merk is. Voeg in dat geval het adres toe aan het doel. Zijn er te weinig vragen, dan zie je bij **Vragen om eerst te volgen** welke je aan Rankshift of Trakkr kunt toevoegen.

## Pauzeren of stoppen

Met **Pauzeren** bij het doel start er niets nieuws, maar tests die al lopen worden nog steeds gemeten. Met **Stoppen** beëindig je één test. Als er op dat moment een wijziging wordt samengevoegd, krijg je dat te zien, omdat je de test dan niet meer kunt stoppen. Schakel **Experimenten uitvoeren** uit via **Bewerken** om alle tests te beëindigen. Zo schakel je experimenten ook uit voor een doel waarop nog niets kan worden uitgevoerd: daar valt niets te pauzeren.

## Wat het niet kan

Een experiment kan niets versturen of uitgeven. Het voegt alleen code samen die je hebt goedgekeurd, en geen andere AI of agent kan via The Machine een experiment starten. Er geldt één beperking als je dit op je eigen computer gebruikt: een gewone [Doe het](do-it.md)-opdracht of overdracht aan een code-agent wordt uitgevoerd alsof jij die uitvoert. Zo’n opdracht kan dus op jouw naam op een knop drukken, net zoals die nu al je bestanden kan wijzigen. Daarom is er een melding.
