---
title: Trakkr
area: connections
summary: Punteggi giornalieri su come le risposte dell’IA menzionano il tuo brand, tramite Trakkr. È solo in lettura.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a6b5993db8d62830
---
## Cosa legge

I punteggi che Trakkr registra per i tuoi brand nelle risposte dell’IA, ad esempio in ChatGPT, Claude, Perplexity e Gemini: gli ultimi 30 giorni al momento della connessione, poi ogni nuovo giorno.

Per ogni giorno: il punteggio di visibilità (da 0 a 100, più alto se le risposte dell’IA ti menzionano prima), la presenza (quante risposte ti menzionano), la posizione media e le menzioni, e i punteggi dei tuoi concorrenti. Ogni giorno aggiorna anche una panoramica degli ultimi 30 giorni, con il tuo punteggio per ogni modello di IA e i siti più citati nelle risposte dell’IA.

Puoi chiedere informazioni su questi numeri in chat o trovarli nella Ricerca. Non generano mai attività.

## Cosa può fare

Trakkr non può fare nulla. Legge soltanto e non modifica mai i tuoi brand, i prompt o le impostazioni.

## Cosa richiede

Una chiave API di Trakkr. L’API di Trakkr è inclusa nel piano Scale. La chiave può leggere fino a cinque brand attivi.

## Connetti

1. In Trakkr: **Esportazioni**, **Chiavi API**. Crea una chiave e copiala.
2. Nella dashboard: **Connessioni**, **Statistiche**, Trakkr. Sul tuo computer, `assistant connect trakkr` te la chiede a sua volta.
3. Incolla la chiave, lascia **Lavoro** (o scegli **Personale**) e premi **Collega**.

La chiave viene verificata subito e la connessione prende il nome del tuo brand. Se in seguito Trakkr non accetta più la chiave, Trakkr in **Connessioni** ti chiede di inserirne una nuova.

## Rimuovi

Nella dashboard: **Connessioni**, apri Trakkr, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
