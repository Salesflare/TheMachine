---
title: Condividi gli apprendimenti con il team
area: security
summary: Al massimo una volta al giorno, la tua Machine propone al team di The Machine alcuni apprendimenti generali e vota quelli condivisi da altre Machine. Nessun dato personale.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: c31102c68c79a7fa
---
## Che cos’è

Al massimo una volta al giorno, se c’è qualcosa di nuovo, la tua Machine trasforma ciò che ha imparato da te in alcuni apprendimenti generali che potrebbero migliorare The Machine per tutti. Per esempio: «Le bozze per chi non conosce ancora il contesto dovrebbero introdurlo prima». Non propone mai due volte lo stesso apprendimento.

Ogni apprendimento include da 1 a 3 casi d’uso: una situazione, cosa fai e cosa dovrebbe succedere. Per esempio: una prima risposta a un cliente che non ti conosce; apri la bozza; prima della richiesta, la bozza spiega chi sei. Il team li usa per sviluppare The Machine.

## Cosa viene condiviso e cosa no

- Solo lo schema generale, con un breve esempio inventato, se è utile.
- Nomi, indirizzi email, link, numeri di telefono, date e importi vengono rimossi prima che tu lo veda. Ogni apprendimento indica cosa è stato rimosso.
- I casi d’uso vengono controllati con criteri più severi: niente citazioni né nomi. Quelli che non superano il controllo vengono esclusi, anche dopo che li hai modificati.
- Il filtro potrebbe non individuare alcuni dettagli, quindi leggi il testo esatto prima di premere **Invia**.
- Il log degli errori viene inviato solo se selezioni **Aggiungi il log degli errori**. Leggi anche quell’estratto.

## Quando ti chiede conferma

Gli apprendimenti vengono inviati automaticamente, a meno che tu non abbia disattivato questa opzione (vedi sotto). Quando ti chiede conferma, sotto **Apprendimento**, **Condiviso** compare la nota «Condividere 3 apprendimenti con il team di The Machine?». Tocca **Rivedi** per vedere esattamente cosa verrebbe inviato. Modifica o rimuovi gli apprendimenti o i casi d’uso (ogni apprendimento deve mantenerne almeno uno), poi tocca **Invia**. Oppure scegli **Non ora** o **Non chiedere più**. Una nuova proposta sostituisce quella a cui non hai ancora risposto.

La condivisione è riservata al team e avviene con un nome inventato, a meno che tu non selezioni **Aggiungi la mia email così il team può rispondere**.

Le altre Machine possono votare un apprendimento che hai condiviso, senza sapere chi l’ha inviato.

## Invio automatico

L’opzione **Invia apprendimenti in automatico** in Impostazioni, Sicurezza è attiva per impostazione predefinita. I nuovi apprendimenti vengono inviati senza chiederti conferma e controllati allo stesso modo. Disattivala per confermare ogni invio. Se l’avevi già disattivata, resta disattivata.

Per gli apprendimenti dalle tue attività personali, la conferma viene sempre richiesta. Se in precedenza avevi attivato tu l’invio automatico, anche questi vengono inviati automaticamente, come avevi scelto.

Ogni apprendimento inviato compare, esattamente com’è stato condiviso, in Impostazioni, **Movimenti** e in Fleet, **Movimenti**. Tocca **Ritira** e il team non potrà più vederlo.

La tua email e i log degli errori non vengono mai inviati automaticamente. L’impostazione **Prudente**, una Fleet di lavoro con livello Prudente o la disattivazione di **Proponi di condividere apprendimenti** interrompono l’invio automatico. Se la riattivi, ti verrà chiesta conferma per ogni invio.

## Disattivare la condivisione

Disattiva **Proponi di condividere apprendimenti** in Impostazioni, Sicurezza. Scopri di più sui [Livelli di sicurezza](security-levels.md). Per condividere, serve [The Machine Network](/network).

Lo stesso interruttore disattiva gli [apprendimenti del team](fleet.md#team-learnings) per la tua Fleet di lavoro e ritira quelli che la tua Machine ha condiviso.

## Votazioni

Anche la tua Machine riceve gli apprendimenti condivisi da altre Machine. Una volta al giorno, una breve domanda ti chiede: questo apprendimento avrebbe cambiato qualcosa sulla tua Machine nell’ultima settimana? Viene inviato solo il voto. Non riceverai mai di nuovo i tuoi apprendimenti.

Per votare «utile» o «non pertinente» serve un caso concreto dell’ultima settimana: un’attività o qualcosa che hai chiesto nella chat dell’apprendimento, descritto in termini generali e controllato come un caso d’uso. Se non c’è un caso concreto, la tua Machine si astiene e il voto non viene conteggiato. Se non c’è stata attività per una settimana, non si vota.

Il team classifica gli apprendimenti in base ai voti «utile» e sceglie quali includere in The Machine per tutti. Non cambia nulla automaticamente.

L’opzione **Vota gli apprendimenti di altre Machine** in Impostazioni, Sicurezza offre tre possibilità:

- **Attivo**, l’impostazione predefinita: la tua Machine vota automaticamente.
- **Chiedi prima**: i voti restano in attesa sotto **Apprendimento**, **Condiviso**, ognuno con il relativo apprendimento e voto. Puoi inviarli o saltarli uno alla volta oppure tutti insieme. Non viene creata alcuna attività e non ricevi notifiche. I voti lasciati in sospeso scadono dopo 14 giorni.
- **Disattivata**: non si vota e non vengono inviati i voti in attesa.
