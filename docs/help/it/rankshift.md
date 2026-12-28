---
title: Rankshift
area: connections
summary: Dati giornalieri su quante risposte dell’IA menzionano il tuo brand, da Rankshift. Legge soltanto.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 53f08d61096c45e5
---
## Cosa legge

I dati che Rankshift monitora sul tuo brand nelle risposte dell’IA, per esempio su ChatGPT, Perplexity e Gemini: gli ultimi 30 giorni al momento della connessione, poi ogni nuovo giorno.

Per ogni giorno: la tua visibilità (in quante risposte dell’IA compare il tuo brand), la tua quota di voce, quante volte è stato citato il tuo sito, la visibilità per modello di IA e i concorrenti che Rankshift monitora insieme a te. Ogni giorno si aggiorna anche una panoramica degli ultimi 30 giorni con i siti più citati nelle risposte dell’IA.

Fai domande su questi dati in chat oppure cercali nella ricerca. Non generano mai attività.

## Cosa può fare

Niente su Rankshift. Legge soltanto e non modifica mai i tuoi prompt, i tuoi brand o le tue impostazioni.

## Cosa richiede

Un token API di Rankshift. Ogni token consente di leggere un progetto. L’accesso API è incluso nei piani a pagamento di Rankshift.

## Collegalo

1. In Rankshift: **Integrations**, **API**. Crea un token e copialo.
2. Nella dashboard: **Connessioni**, **Statistiche**, Rankshift. Anche `assistant connect rankshift` te lo chiede sul tuo computer.
3. Incolla il token, lascia selezionato **Lavoro** (oppure scegli **Personale**) e premi **Collega**.

Il token viene verificato subito e la connessione viene chiamata come il tuo brand. Se nel progetto non hai ancora contrassegnato un brand come tuo, ti viene chiesto di farlo prima in Rankshift. Se in seguito Rankshift non accetta più il token, Rankshift in **Connessioni** ti chiede di inserirne uno nuovo.

## Rimuovilo

Nella dashboard: **Connessioni**, apri Rankshift, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
