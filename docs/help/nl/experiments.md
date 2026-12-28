---
title: Experimenten
area: cards
summary: Test wat ervoor zorgt dat je vaker wordt genoemd in antwoorden van AI. The Machine vindt de onderwerpen en schrijft de pagina’s. Jij start elke test en hij vertelt eerlijk wat die heeft opgeleverd.
covers: experiments
code: machine/experiments, machine/app/goals.py, dashboard/todos-experiment.js
translated: c2e117f1fb039430
---
Een doel kan experimenten uitvoeren: kleine tests om te zien wat eraan bijdraagt. Dat werkt nu voor één soort doel: vaker genoemd worden in antwoorden van AI-assistenten zoals ChatGPT, met [Rankshift](rankshift.md) of [Trakkr](trakkr.md) gekoppeld.

Experimenten worden eerst op een paar Machines getest, dus misschien zie je ze nog niet.

## Inschakelen

Open in **Leren** **Wat ik geleerd heb**. Druk onder **Doelen** bij een doel op **Bewerken**, vink **Experimenten uitvoeren** aan en sla op. Met **AI die hij kan gebruiken** stel je in hoeveel van je AI-model hij per week mag gebruiken: **Een beetje**, **Normaal** of **Veel**.

Ongeveer één keer per week bekijkt hij je cijfers voor onderwerpen waarbij concurrenten wel en jij nauwelijks wordt genoemd. Als een test iets kan opleveren, krijg je een to-do met de pagina’s die hij heeft geschreven, uitsluitend op basis van wat er op je eigen website staat.

## Een test starten

De to-do bevat de hele test: wat er verandert, wat hij heeft vastgesteld en hoe het resultaat wordt beoordeeld. Welke onderwerpen een pagina krijgen, wordt willekeurig bepaald. De andere onderwerpen blijven zoals ze zijn, zodat je ze kunt vergelijken.

1. Open elke pagina, druk op **Kopiëren** en plak de tekst op je website. De koppen en vetgedrukte tekst worden ook gekopieerd.
2. Druk op **Staat live**. Daarmee start alleen de meting. The Machine publiceert de pagina’s niet voor je.

## Als je website in GitHub staat

Als GitHub is gekoppeld en je Claude als AI gebruikt op je eigen Linux-computer, vraagt **Bewerken** bij het doel ook naar je **GitHub-repository van de website**. Nieuwe tests voegen de wijziging dan toe aan de code van je website, klaar om samen te voegen.

Alleen paginabestanden kunnen worden aangepast, zoals tekst, stijlen en templates. Pakketten, scripts en instellingen worden nooit aangepast. Bestanden met sleutels worden niet gelezen.

**Code voor** in de to-do toont elke regel. Met **Samenvoegen en starten** maakt hij een pull request met precies die code en voegt hij die samen zodra de controles slagen, voor zover je repository dat toestaat. Als er een controle nodig is, wacht hij daarop. Gebruikt je repository een mergewachtrij, dan moet je het pull request zelf samenvoegen. Als een controle mislukt, wordt er niets samengevoegd en legt een to-do uit waarom.

De code wordt toegevoegd aan de nieuwste versie van je website. Als een van dezelfde bestanden sindsdien is gewijzigd, hernoemd of verwijderd, wordt er niets samengevoegd en krijg je een nieuw voorstel. In het zeldzame geval dat dit precies tijdens het samenvoegen gebeurt, meldt een to-do dat en wordt er niets gemeten.

Samenvoegen publiceert de wijziging ook, als je repository dat doet. De meting start zodra GitHub aangeeft dat je website is bijgewerkt, of wanneer je op **Staat live** drukt.

## Een voorstel opzijzetten

Met **Ander voorstel** zet je het voorstel opzij voor een ander. Met **Niet nodig** zet je het voorgoed opzij: dezelfde test komt pas terug als het doel of de cijfers echt veranderen. Een voorstel dat je laat liggen, verdwijnt na twee weken.

Elke start verschijnt in [Activiteit](activity.md) en geeft een melding, zodat je het merkt als je een test niet zelf hebt gestart.

## Het resultaat

Na zes weken vertelt een to-do of de test heeft gewerkt, niet heeft geholpen of geen uitsluitsel geeft. De eerste twee weken tellen niet mee, omdat een pagina eerst gevonden moet worden. De test eindigt eerder als de onderwerpen met een nieuwe pagina duidelijk minder scoren. **Wat ik heb geleerd** bij het doel bewaart elk resultaat en het volgende voorstel bouwt daarop voort.

Bij weinig onderwerpen kan hij een kleinere test voorstellen. Die kan laten zien dat je onderwerpen meer zijn gestegen dan de andere, maar niet dat de pagina’s daarvoor hebben gezorgd.

## Als er geen test is

Bij het doel staat waarom: er is niets gekoppeld dat de resultaten meet, er is te weinig geschiedenis, je volgt te weinig vragen of hij weet niet wat de website van je merk is. Voeg dan het adres toe aan het doel. Als er te weinig vragen zijn, zie je bij **Vragen om eerst te volgen** welke vragen je aan Rankshift of Trakkr kunt toevoegen.

## Pauzeren of stoppen

Met **Pauzeren** bij het doel starten er geen nieuwe tests, maar lopende tests worden nog wel gemeten. **Stoppen** beëindigt één test. Als er op dat moment een wijziging wordt samengevoegd, laat hij dat weten, omdat je die niet meer kunt stoppen. Vink **Experimenten uitvoeren** uit bij **Bewerken** om alle tests te beëindigen. Zo schakel je experimenten ook uit voor een doel waarvoor nog niets kan worden uitgevoerd. Daar valt namelijk niets te pauzeren.

## Wat niet kan

Een experiment kan niets versturen of uitgeven. Hij voegt alleen code samen die je hebt goedgekeurd. Via The Machine kan geen andere AI of agent een experiment starten. Er is één beperking op je eigen computer: een gewone [Doe het](do-it.md)-opdracht of een overdracht aan een codeeragent wordt uitgevoerd alsof jij die uitvoert. Die kan dus namens jou op knoppen drukken, net zoals die nu al je bestanden kan aanpassen. Daarom krijg je die melding.
