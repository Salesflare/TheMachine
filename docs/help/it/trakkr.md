---
title: Trakkr
area: connections
summary: Punteggi giornalieri su come le risposte dell’IA menzionano il tuo brand, tramite Trakkr. È solo in lettura.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: d7453e9a607e5249
---
## Cosa legge

I punteggi che Trakkr registra per i tuoi brand nelle risposte dell’IA, ad esempio in ChatGPT, Claude, Perplexity e Gemini: gli ultimi 30 giorni al momento della connessione, poi ogni nuovo giorno.

Per ogni giorno: il punteggio di visibilità (da 0 a 100, più alto se le risposte dell’IA ti menzionano prima), la presenza (quante risposte ti menzionano), la posizione media e le menzioni, e i punteggi dei tuoi concorrenti. Ogni giorno aggiorna anche una panoramica degli ultimi 30 giorni, con il tuo punteggio per ogni modello di IA e i siti più citati nelle risposte dell’IA.

Puoi chiedere informazioni su questi numeri in chat o trovarli nella Ricerca. Non generano mai attività.

## Cosa può fare

Trakkr non può fare nulla. Legge soltanto e non modifica mai i tuoi brand, i prompt o le impostazioni.

## Cosa richiede

Il tuo account Trakkr deve avere uno dei suoi piani a pagamento. Senza il piano Scale non ti serve una chiave API. Legge fino a cinque brand attivi che puoi vedere lì.

Se il tuo piano non include i concorrenti o i siti citati, non li vedrai nemmeno qui. Con il piano Scale puoi usare una chiave API.

## Connetti

1. Nella dashboard: **Connessioni**, **Statistiche**, Trakkr. Puoi usare anche `assistant connect trakkr` sul tuo computer.
2. Mantieni **Lavoro** (oppure scegli **Personale**) e premi **Accedi con Trakkr**.
3. Premi **Apri Trakkr** e autorizza l’accesso. La procedura continua automaticamente. Se il browser mostra una pagina che non si apre, copia il suo indirizzo e incollalo qui.

Per usare una chiave: premi **Usa una chiave API**. Creane una in Trakkr, in **Esportazioni**, **Chiavi API**, incollala e premi **Collega**.

Legge subito i tuoi brand e dà alla connessione il loro nome. Se Trakkr termina l’accesso o rifiuta la chiave, nella sezione **Connessioni** ti verrà chiesto di collegare di nuovo Trakkr. Ogni altro spazio di lavoro Trakkr richiede una connessione separata: aggiungilo con **+ Aggiungi**.

Hai già effettuato la connessione con una chiave? Accedi allo stesso modo. La connessione conserva la cronologia e non importa di nuovo gli stessi dati.

## Rimuovi

Nella dashboard: **Connessioni**, apri Trakkr, **Dettagli**, poi **Disconnetti**. I dati già importati restano. L’accesso viene rimosso dalla tua Machine; puoi anche revocarlo in Trakkr, in **Impostazioni**, **API e MCP**.
