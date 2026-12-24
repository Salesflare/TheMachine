---
title: Dettagli dell’organizzazione
area: graph
summary: Settore, dimensioni, sede e logo di ogni organizzazione, cercati tramite il suo indirizzo web.
covers: enrichment
code: machine/sources/enrichment.py, machine/graph/core.py, dashboard.html
order: 5
translated: 2e38f4609fd17456
---
## Da dove provengono

- Su una Machine ospitata, i dettagli delle organizzazioni vengono cercati per te, senza costi.
- Sul tuo computer, la ricerca è disattivata finché non aggiungi una chiave per un servizio di ricerca, come Apollo, People Data Labs o Hunter. Consulta la [guida alla configurazione](https://github.com/Salesflare/TheMachine/blob/main/docs/configuration.md).

Viene inviato solo l’indirizzo web dell’organizzazione, mai i tuoi messaggi o le persone che conosci lì. Una Machine ospitata, o una sulla The Machine Network, effettua fino a 1,000 ricerche al giorno; altrimenti, fino a 50. I dati vengono aggiornati ogni 90 giorni. I siti condivisi e i provider di posta, come gmail.com, non vengono mai cercati. Per le persone la ricerca è separata: consulta [Ruolo e foto](people.md#job-title-and-photo).

Se la ricerca non trova un logo, The Machine usa l’icona indicata dal sito web dell’organizzazione e la salva sulla tua Machine. Nessun servizio di loghi scopre con chi hai a che fare. Se sono disponibili entrambi, negli spazi più piccoli, come la riga di un’attività, viene mostrata l’icona quadrata.

Se disponibili, sotto la descrizione vengono mostrate fino a 5 specializzazioni dell’organizzazione. Puoi filtrare l’elenco delle organizzazioni per specializzazione: **Filtra**, poi **Specializzazione**. Se la ricerca di una persona trova anche i dettagli della sua azienda, questi vengono aggiunti all’organizzazione, che non deve quindi essere cercata a parte. I dettagli cercati negli ultimi 90 giorni restano invariati.

## Correggi un’organizzazione errata

Nella pagina dell’organizzazione:

- **Modifica** per cambiare nome, settore, dimensioni, sede, anno di fondazione, descrizione, sito web, LinkedIn, note e il tuo rapporto con l’organizzazione. Le modifiche restano salvate. Svuota un campo per ripristinare il valore trovato con la ricerca.
- Se è stata selezionata l’azienda sbagliata, scegli **Azienda sbagliata, cancella i dettagli** in **Modifica**.
- Dopo aver cancellato i dettagli, puoi scegliere **Cercalo di nuovo** per cercare dati aggiornati.
