---
title: Condividere gli apprendimenti con il team
area: security
summary: Al massimo una volta al giorno, invia al team di The Machine alcuni apprendimenti generali e vota quelli delle altre Machine.
covers: share-learnings
code: machine/learning/team_learnings.py, dashboard.html
order: 3
translated: e9c729ea48da8198
---
## Cos’è

Al massimo una volta al giorno, se c’è qualcosa di nuovo, la tua Machine trasforma ciò che ha imparato da te in alcuni apprendimenti generali che potrebbero migliorare The Machine per tutti. Per esempio: «Le bozze per chi non conosce ancora il contesto dovrebbero spiegarglielo prima». Non propone mai due volte lo stesso apprendimento.

Ogni apprendimento include da 1 a 3 casi d’uso: una situazione, cosa fai e cosa dovrebbe succedere. Per esempio: una prima risposta a un cliente che non ti conosce; apri la bozza; prima di fare la richiesta, spiega chi sei. Il team li usa come base per il proprio lavoro.

## Cosa viene condiviso e cosa no

- Solo lo schema generale, con un breve esempio inventato, se utile.
- Non condivide nulla da una conversazione impostata su **Solo tu** né da una conversazione con una persona che tieni riservata.
- Nomi, indirizzi email, link, numeri di telefono, date e importi vengono rimossi prima, per quanto possibile. Ogni apprendimento indica cosa è stato rimosso.
- I casi d’uso vengono controllati con criteri più rigorosi: niente citazioni né nomi. Se un caso non supera il controllo, viene escluso, anche dopo che lo modifichi.
- Il filtro potrebbe non rilevare alcuni dettagli. Quando te lo chiede, leggi il testo esatto prima di selezionare **Invia**.
- Il log degli errori viene inviato solo se selezioni **Aggiungi il log degli errori**. Leggi anche quell’estratto.

## Quando te lo chiede

Gli apprendimenti vengono inviati automaticamente, a meno che tu non abbia scelto di ricevere una richiesta o che provengano da attività Personali (vedi sotto).

Quando te lo chiede, compare una nota in **Apprendimento**, **Condiviso** con il messaggio «Condividere 3 apprendimenti con il team di The Machine?». Tocca **Rivedi** per vedere esattamente cosa verrebbe condiviso. Modifica o rimuovi gli apprendimenti o i casi d’uso (ogni apprendimento deve conservarne almeno uno), poi tocca **Invia**. Oppure scegli **Non ora** o **Non chiedere più**. Una proposta più recente sostituisce quella a cui non hai ancora risposto.

La condivisione resta riservata al team e viene inviata con un nome inventato, a meno che tu non selezioni **Aggiungi la mia email così il team può rispondere**.

Le altre Machine possono votare un apprendimento che hai condiviso, senza sapere chi l’ha inviato.

## Invio automatico

I nuovi apprendimenti vengono inviati senza chiedertelo, dopo gli stessi controlli. Se avevi scelto di ricevere una richiesta ogni volta, questa preferenza resta attiva.

Per gli apprendimenti ricavati dalle tue attività Personali, la tua Machine chiede comunque il permesso. Il tuo modo di scrivere, se la tua Machine l’ha appreso da un’attività Personale, non viene incluso, quindi non ti viene chiesto di condividerlo. Se in precedenza avevi attivato l’invio automatico anche per questi apprendimenti, vengono inviati automaticamente, come avevi scelto.

Tutti gli apprendimenti inviati, anche quelli inviati automaticamente, sono elencati esattamente come sono stati condivisi in Impostazioni, **Movimenti** e in Fleet, **Movimenti**. Tocca **Ritira** per impedirne la visualizzazione al team. La tua Machine lo fa automaticamente se una Nota da cui ha appreso si rivela troppo privata.

La tua email e i log degli errori non vengono mai inviati automaticamente. In una Fleet di lavoro con livello **Prudente**, te lo chiede ogni volta. Il livello **Prudente** o la disattivazione di **Aiuta a migliorare The Machine** interrompono l’invio degli apprendimenti.

## Disattivare la condivisione

Disattiva **Aiuta a migliorare The Machine** in Impostazioni, Sicurezza. Con questo interruttore il team riceve consigli generali, voti sui consigli, [argomenti dell’aiuto](help-chat.md#what-the-team-sees) e [segnalazioni di errore](error-reports.md). Nomi, indirizzi, numeri e date vengono rimossi prima, per quanto possibile. I tuoi messaggi, le tue attività e le tue bozze non vengono mai condivisi. Serve [The Machine Network](/network).

Quando riattivi l’interruttore, le opzioni che avevi disattivato separatamente restano disattivate. La voce sotto l’interruttore indica quali sono; tocca **Attiva tutto** per riattivarle tutte. Vedi anche [Livelli di sicurezza](security-levels.md).

Lo stesso interruttore disattiva gli [apprendimenti del team](fleet.md#team-learnings) per la tua Fleet di lavoro e ritira quelli che la tua Machine aveva condiviso.

## Votare

Anche la tua Machine riceve gli apprendimenti delle altre Machine. Una volta al giorno, un breve controllo chiede: questo apprendimento avrebbe cambiato qualcosa sulla tua Machine nell’ultima settimana? Viene inviato solo il voto, con una breve motivazione espressa in termini generali. I tuoi apprendimenti non ti vengono mai riproposti.

Per votare utile o non pertinente serve un caso concreto dell’ultima settimana: un’attività o qualcosa che hai chiesto nella sua chat, descritto in termini generali e verificato come un caso d’uso. Se non ne trova uno, la tua Machine si astiene e il voto non viene conteggiato. Se non c’è stata alcuna attività per una settimana, non si vota.

Il team classifica gli apprendimenti in base ai voti utili e sceglie quali includere in The Machine per tutti. Non cambia nulla automaticamente.

La tua Machine vota automaticamente. Se prima avevi scelto un’altra impostazione, resta invariata:

- **Chiedi prima**: i voti restano in **Apprendimento**, **Condiviso**, ognuno con il relativo apprendimento e voto. Inviali o saltali uno alla volta oppure tutti insieme. Non viene creata alcuna attività né inviata alcuna notifica. I voti che lasci in sospeso scadono dopo 14 giorni.
- **Disattivata**: non si vota e non vengono inviati i voti in sospeso.
