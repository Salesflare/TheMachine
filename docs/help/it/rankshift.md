---
title: Rankshift
area: connections
summary: Dati giornalieri su quante volte le risposte dell’IA menzionano il tuo brand, da Rankshift. Legge soltanto.
covers: connector:rankshift
code: connectors/rankshift.py, onboarding.py
site: Connect, Remove
translated: 28d9bf8cf2596a21
---
## Cosa legge

I dati che Rankshift raccoglie sul tuo brand nelle risposte dell’IA, ad esempio su ChatGPT, Perplexity e Gemini: quelli degli ultimi 30 giorni al momento della connessione, poi quelli di ogni nuovo giorno.

Per ogni giorno: la tua visibilità (in quante risposte dell’IA compare il tuo brand), la tua quota di voce, la frequenza con cui viene citato il tuo sito, la visibilità per modello di IA e i concorrenti che Rankshift monitora insieme a te. Ogni giorno si aggiorna anche una panoramica degli ultimi 30 giorni con i siti più citati nelle risposte dell’IA.

[Pagine](pages.md) e la chat possono usare questi dati e citarli come fonti. Non creano mai attività.

## Cosa può fare

Rankshift non esegue alcuna azione. Legge soltanto e non modifica mai i tuoi prompt, i tuoi brand o le tue impostazioni.

## Cosa richiede

Un token API di Rankshift. Un token consente di leggere un progetto. L’accesso API è incluso nei piani a pagamento di Rankshift.

## Connetti

1. In Rankshift: **Integrazioni**, **API**. Crea un token e copialo.
2. Nella dashboard: **Connessioni**, **+ Aggiungi**, Rankshift. Sul tuo computer, anche `assistant connect rankshift` te lo chiede.
3. Incolla il token, lascia selezionato **Lavoro** (oppure scegli **Personale**) e premi **Collega**.

Il token viene verificato subito e la connessione prende il nome del tuo brand. Se il progetto non ha ancora un brand contrassegnato come tuo, ti chiede di farlo prima in Rankshift. Se in seguito Rankshift rifiuta il token, Rankshift in **Connessioni** ti chiede di inserirne uno nuovo.

Rankshift è in fase di test iniziale su alcune Machine, quindi potrebbe non comparire ancora sotto **+ Aggiungi**.

## Rimuovi

Nella dashboard: **Connessioni**, apri Rankshift, **Dettagli**, poi **Disconnetti**. I dati già importati restano.
