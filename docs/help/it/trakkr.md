---
title: Trakkr
area: connections
summary: Punteggi giornalieri di Trakkr su come le risposte dell’IA menzionano il tuo brand. Legge soltanto.
covers: connector:trakkr
code: connectors/trakkr.py, onboarding.py
site: Connect, Remove
translated: a5897258e8152dc0
---
## Cosa legge

I punteggi che Trakkr registra per i tuoi brand nelle risposte dell’IA, ad esempio su ChatGPT, Claude, Perplexity e Gemini: gli ultimi 30 giorni al momento della connessione, poi ogni nuovo giorno.

Per ogni giorno: il tuo punteggio di visibilità (da 0 a 100, più alto se le risposte dell’IA ti menzionano prima), la presenza (quante risposte ti menzionano), la posizione media e le menzioni, oltre ai punteggi dei tuoi concorrenti. Ogni giorno aggiorna anche una panoramica degli ultimi 30 giorni con il tuo punteggio per ogni modello di IA e i siti citati più spesso nelle risposte dell’IA.

[Pagine](pages.md) e la chat possono usare questi dati e citarli come fonti. Non creano mai attività.

## Cosa può fare

Trakkr non può fare nulla. Legge soltanto e non modifica mai i tuoi brand, i prompt o le impostazioni.

## Cosa richiede

Una chiave API di Trakkr. L’API di Trakkr è inclusa nel piano Scale. Può leggere fino a cinque brand attivi visibili con la chiave.

## Connetti Trakkr

1. In Trakkr: **Exports**, **API keys**. Crea una chiave e copiala.
2. Nella dashboard: **Connessioni**, **+ Aggiungi**, Trakkr. Anche `assistant connect trakkr` te la chiede sul tuo computer.
3. Incolla la chiave, lascia selezionato **Lavoro** (oppure scegli **Personale**) e premi **Collega**.

La chiave viene verificata subito e la connessione prende il nome del tuo brand. Se in seguito Trakkr rifiuta la chiave, Trakkr in **Connessioni** ti chiederà di inserirne una nuova.

Trakkr è in fase di test su alcune Machine, quindi potrebbe non comparire ancora in **+ Aggiungi**.

## Rimuovi Trakkr

Nella dashboard: **Connessioni**, apri Trakkr, seleziona **Dettagli**, poi **Disconnetti**. I dati già importati restano.
