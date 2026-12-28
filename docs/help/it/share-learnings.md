---
title: Condividere gli apprendimenti con il team
area: security
summary: Al massimo una volta al giorno, propone al team di The Machine alcuni apprendimenti generali e vota quelli delle altre Machine. Niente di personale.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: 9b971e51616bbfe3
---
## Cos’è

Al massimo una volta al giorno, se c’è qualcosa di nuovo, la tua Machine trasforma ciò che ha imparato da te in alcuni apprendimenti generali che potrebbero migliorare The Machine per tutti. Per esempio: «Le bozze per chi non conosce ancora il contesto dovrebbero spiegarglielo prima». Non propone mai due volte lo stesso apprendimento.

Ogni apprendimento include da 1 a 3 casi d’uso: una situazione, cosa fai e cosa dovrebbe succedere. Per esempio: una prima risposta a un cliente che non ti conosce; apri la bozza; prima di fare la richiesta, spiega chi sei. Il team li usa come base per il proprio lavoro.

## Cosa viene condiviso e cosa no

- Solo lo schema generale, con un breve esempio inventato, se utile.
- Nomi, indirizzi email, link, numeri di telefono, date e importi vengono rimossi prima che tu possa vedere l’apprendimento. Ogni apprendimento indica cosa è stato rimosso.
- I casi d’uso vengono controllati con criteri più rigorosi: niente citazioni né nomi. Se un caso non supera il controllo, viene escluso, anche dopo che lo modifichi.
- I filtri potrebbero non rilevare alcuni dettagli, quindi leggi il testo esatto prima di **Invia**.
- Il log degli errori viene inviato solo se selezioni **Aggiungi il log degli errori**. Leggi anche quell’estratto.

## Quando te lo chiede

Gli apprendimenti vengono inviati automaticamente, a meno che tu non abbia disattivato questa opzione (vedi sotto). Quando te lo chiede, sotto **Apprendimento**, **Condiviso** compare la nota «Condividere 3 apprendimenti con il team di The Machine?». Tocca **Rivedi** per vedere esattamente cosa verrebbe inviato. Modifica o rimuovi qualsiasi apprendimento o caso d’uso (ogni apprendimento deve mantenerne almeno uno), poi tocca **Invia**. Oppure scegli **Non ora** o **Non chiedere più**. Una nuova proposta sostituisce quella a cui non hai ancora risposto.

La condivisione resta riservata al team e viene inviata con un nome inventato, a meno che tu non selezioni **Aggiungi la mia email così il team può rispondere**.

Le altre Machine possono votare un apprendimento che hai condiviso, senza sapere chi l’ha inviato.

## Invio automatico

**Invia apprendimenti in automatico** in Impostazioni, Sicurezza è attivo per impostazione predefinita. I nuovi apprendimenti vengono inviati senza chiedertelo e controllati allo stesso modo. Disattivalo per decidere ogni volta. Se l’avevi già disattivato, rimane disattivato.

Per le attività personali, la tua Machine chiede sempre prima. Se in precedenza avevi attivato tu l’invio automatico, anche queste vengono inviate automaticamente, come hai scelto.

Ogni apprendimento inviato compare, esattamente com’è stato inviato, in Impostazioni, **Movimenti** e in Fleet, **Movimenti**. Tocca **Ritira** e il team non lo vedrà più. La tua Machine lo fa automaticamente se si accorge che una nota da cui ha imparato è troppo personale.

La tua email e i log degli errori non vengono mai inviati automaticamente. Impostare **Prudente**, usare una Fleet di lavoro impostata su Prudente o disattivare **Proponi di condividere apprendimenti** interrompe l’invio automatico. Se riattivi l’opzione, la tua Machine te lo chiederà ogni volta.

## Disattivare la condivisione

Disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Scopri di più sui [Livelli di sicurezza](security-levels.md). Per condividere serve [The Machine Network](/network).

Lo stesso interruttore disattiva gli [apprendimenti del team](fleet.md#team-learnings) per la tua Fleet di lavoro e ritira quelli che la tua Machine aveva condiviso.

## Votare

Anche la tua Machine riceve gli apprendimenti delle altre Machine. Una volta al giorno ti chiede brevemente: avrebbe cambiato qualcosa sulla tua Machine nell’ultima settimana? Viene inviato solo il voto. Non ricevi mai i tuoi apprendimenti.

Per votare utile o non pertinente serve un caso concreto dell’ultima settimana: un’attività o qualcosa che hai chiesto nella sua chat, descritto in termini generali e verificato come un caso d’uso. Se non ne trova uno, la tua Machine si astiene e il voto non viene conteggiato. Se non c’è stata alcuna attività per una settimana, non si vota.

Il team classifica gli apprendimenti in base ai voti utili e sceglie quali includere in The Machine per tutti. Non cambia nulla automaticamente.

**Vota gli apprendimenti di altre Machine** in Impostazioni, Sicurezza offre tre opzioni:

- **Attivo**, l’opzione predefinita: la tua Machine vota automaticamente.
- **Chiedi prima**: i voti restano in **Apprendimento**, **Condiviso**, ognuno con il relativo apprendimento e voto. Inviali o saltali uno alla volta oppure tutti insieme. Non viene creata alcuna attività né inviata alcuna notifica. I voti che lasci in sospeso scadono dopo 14 giorni.
- **Disattivata**: non si vota e non vengono inviati i voti in sospeso.
