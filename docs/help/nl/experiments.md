---
title: Experimenten
area: cards
summary: Test wat ervoor zorgt dat je vaker wordt genoemd in AI-antwoorden. The Machine vindt de onderwerpen en schrijft de pagina’s. Jij start elke test en hij vertelt je eerlijk wat het resultaat is.
covers: experiments
code: machine/experiments, goals_app.py, dashboard/todos-experiment.js
translated: 88d588fcb945aa4b
---
Een doel kan experimenten uitvoeren: kleine tests om te zien wat eraan bijdraagt. Dat werkt nu voor één soort doel: vaker genoemd worden in antwoorden van AI-assistenten zoals ChatGPT, met [Rankshift](rankshift.md) of [Trakkr](trakkr.md) gekoppeld.

Experimenten worden eerst op een paar Machines uitgeprobeerd, dus je ziet ze misschien nog niet.

## Inschakelen

Ga naar **Geleerd**, open **Doelen**, klik bij een doel op **Bewerken**, vink **Experimenten uitvoeren** aan en sla je wijzigingen op. Met **AI die hij kan gebruiken** stel je in hoeveel van je AI-model hij elke week mag gebruiken: **Een beetje**, **Normaal** of **Veel**.

Ongeveer één keer per week bekijkt hij je cijfers voor onderwerpen waarbij concurrenten worden genoemd en jij bijna niet. Als een test je iets kan leren, krijg je een to-do met de pagina’s die hij heeft geschreven, alleen op basis van wat er op je eigen website staat.

## Een test starten

De to-do bevat de hele test: wat er zou veranderen, wat hij heeft gezien en hoe het resultaat wordt beoordeeld. Loting bepaalt voor welke onderwerpen een pagina wordt gemaakt. De andere onderwerpen blijven zoals ze zijn, zodat je ze kunt vergelijken.

1. Open elke pagina, klik op **Kopiëren** en plak de tekst op je website. Koppen en vetgedrukte tekst worden meegekopieerd.
2. Klik op **Staat live**. Daarmee begint alleen de meting. The Machine publiceert of verstuurt niets.

Met **Ander voorstel** zet je de test opzij en krijg je een ander voorstel. Met **Niet nodig** zet je hem voorgoed opzij: dezelfde test komt niet terug tenzij het doel of de cijfers echt veranderen. Een voorstel dat je laat liggen, verdwijnt na twee weken.

Elke keer dat je een test start, zie je dat in [Activiteit](activity.md) en krijg je een melding. Zo merk je het als er een test is gestart die jij niet hebt gestart.

## Het resultaat

Na zes weken krijg je een to-do met de uitslag: de test werkte, hielp niet of er is geen uitsluitsel. De eerste twee weken tellen niet mee, omdat een pagina eerst gevonden moet worden. De test eindigt eerder als het aantal onderwerpen met een nieuwe pagina duidelijk daalt. Bij **Wat ik heb geleerd** op het doel worden alle resultaten bewaard. Het volgende voorstel bouwt daarop voort.

Bij weinig onderwerpen kan hij een kleinere test voorstellen. Die kan laten zien dat je onderwerpen meer zijn gestegen dan de andere, maar nooit dat de pagina’s daarvoor hebben gezorgd.

## Als er geen test is

Bij het doel staat waarom: niets wat je hebt gekoppeld houdt dit bij, er zijn te weinig historische gegevens, je volgt te weinig vragen of hij kent de website van je merk niet. Voeg dan het adres van de website toe aan het doel. Als je te weinig vragen volgt, zie je bij **Vragen om eerst te volgen** welke vragen je aan Rankshift of Trakkr kunt toevoegen.

## Pauzeren of stoppen

Klik bij het doel op **Pauzeren**: er starten geen nieuwe tests, maar lopende tests worden nog wel gemeten. Met **Stoppen** beëindig je één test. Schakel **Experimenten uitvoeren** uit bij **Bewerken** om alle tests te beëindigen. Zo schakel je het ook uit voor een doel waarvoor nog geen tests kunnen worden uitgevoerd. Daar valt immers niets te pauzeren.

## Wat het niet kan

Een experiment kan niets versturen, publiceren, samenvoegen of uitgeven. Ook kan geen andere AI of agent via The Machine een experiment starten. Er geldt één beperking op je eigen computer: een gewone [Doe het](do-it.md)-opdracht of een overdracht aan een codeeragent wordt uitgevoerd alsof jij die uitvoert. Die kan dus iets voor je aanklikken, net zoals hij nu al je bestanden kan wijzigen. Daarom krijg je daar een melding van.
