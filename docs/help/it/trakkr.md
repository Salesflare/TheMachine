---
title: Trakkr
area: connections
summary: Punteggi giornalieri su come le risposte dell’IA menzionano il tuo brand, tramite Trakkr. È solo in lettura.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove, API and MCP
translated: 67eae9f38603ee96
---
## Cosa legge

I punteggi che Trakkr registra per i tuoi brand nelle risposte dell’IA, ad esempio in ChatGPT, Claude, Perplexity e Gemini: gli ultimi 30 giorni al momento della connessione, poi ogni nuovo giorno.

Per ogni giorno: il punteggio di visibilità (da 0 a 100, più alto se le risposte dell’IA ti menzionano prima), la presenza (quante risposte ti menzionano), la posizione media e le menzioni, e i punteggi dei tuoi concorrenti. Ogni giorno aggiorna anche una panoramica degli ultimi 30 giorni, con il tuo punteggio per ogni modello di IA e i siti più citati nelle risposte dell’IA.

Puoi chiedere informazioni su questi numeri in chat o trovarli nella Ricerca. Non generano mai attività.

## Cosa può fare

Niente in Trakkr. Legge soltanto e non modifica mai i tuoi brand, i prompt o le impostazioni.

## Cosa richiede

La tua autorizzazione in Trakkr, con uno qualsiasi dei suoi piani a pagamento. Senza il piano Scale non ti serve una chiave API. Legge fino a cinque brand attivi che puoi vedere lì.

Se il tuo piano non include i concorrenti o i siti citati, non li vedrai nemmeno qui. Con il piano Scale puoi usare una chiave API.

## Connetti

1. Nella dashboard: **Connessioni**, **Statistiche**, Trakkr. Con una chiave API funziona anche `assistant connect trakkr`.
2. Mantieni **Lavoro** (oppure scegli **Personale**) e premi **Accedi con Trakkr**.
3. Premi **Apri Trakkr** e autorizza l’accesso. La procedura continua automaticamente.

Per usare una chiave: premi **Usa una chiave API**. Creane una in Trakkr, in **Esportazioni**, **Chiavi API**, incollala e premi **Collega**.

Legge subito i tuoi brand e assegna alla connessione il loro nome. Se Trakkr termina la sessione o rifiuta la chiave, Trakkr in **Connessioni** ti chiede di connetterti di nuovo. Un altro spazio di lavoro Trakkr richiede una connessione separata: scegli di nuovo Trakkr in **Aggiungine un altro**.

Hai già effettuato la connessione con una chiave? Accedi allo stesso modo. La connessione conserva lo storico e non importa di nuovo gli stessi dati.

## Rimuovi

Nella dashboard: **Connessioni**, apri Trakkr, **Dettagli**, poi **Disconnetti**. I dati già importati restano. L’accesso viene rimosso dalla tua Machine; puoi anche revocarlo in Trakkr, in **Impostazioni**, **API e MCP**.
