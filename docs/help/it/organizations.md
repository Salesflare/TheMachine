---
title: Organizzazioni
area: graph
summary: Le aziende nei tuoi messaggi: la loro pagina, le persone e i progetti, e come aggiungerle, modificarle o unirle.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: e5677147ceb7cacb
---
Aziende ricavate dagli indirizzi e dai nomi nei tuoi messaggi. Settore, dimensioni, sede e logo vengono cercati automaticamente: consulta [Dettagli dell’organizzazione](organization-data.md).

## La pagina di un’organizzazione

È strutturata come quella di una persona: logo, nome e attività, una riga su come siete in contatto, poi **Contatto** (sito web e LinkedIn), **Con te** (che ruolo ha per te), le persone che ne fanno parte e la **Cronologia**.

I **Progetti** mostrano prima quelli aperti, ciascuno con la propria fase. **Documenti** elenca i documenti di cui le persone dell’organizzazione sono proprietarie o che hanno modificato per ultime ([Documenti](docs.md#on-people-and-projects)). La cronologia raccoglie i messaggi delle persone, le conversazioni Intercom provenienti dal suo dominio e gli aggiornamenti dei suoi progetti. Consulta [Cronologia](people.md#timeline).

**Chiedi a Fleet chi la conosce** trova un contatto tramite la tua Fleet.

## Aggiungere un’organizzazione

Seleziona **Nuova organizzazione** in alto nella sezione Organizzazioni, oppure **+** nella barra in alto sul telefono. Inserisci il nome e il sito web. Se nel tuo Graph ce n’è già una simile, il modulo la mostra per prima, così puoi aprire quella invece di aggiungerne una nuova. **Aggiungi** apre la nuova pagina.

Puoi eliminare un’organizzazione che hai aggiunto dal menu **⋯**, purché non contenga persone.

## Modificare un’organizzazione

Seleziona **Modifica** in alto per cambiare i dettagli e il ruolo dell’organizzazione per te. Per cambiare il logo, fai clic su di esso: seleziona **Carica un’immagine**, scegli una delle immagini trovate oppure **Rimuovi foto**. Un nuovo logo si apre per intero nel cerchio di ritaglio, su sfondo bianco, così anche un’immagine larga si adatta. Trascinala e ingrandiscila per modificarne l’inquadratura, poi seleziona **Salva**.

## Unire due organizzazioni

Le organizzazioni che sembrano doppioni vengono conteggiate in alto nella sezione Organizzazioni. Seleziona **Rivedi** per esaminarle alla voce **Stessa organizzazione?**: scegli **Unisci** oppure **Non è la stessa**.

Per unirle autonomamente, dal menu **⋯** della pagina di un’organizzazione seleziona **Stessa organizzazione di…**. L’organizzazione diventerà parte di un’altra, insieme alle sue persone, ai progetti e alle note.

Seleziona **Aggiungi un sito web…** per aggiungere un altro dei suoi siti, ad esempio il dominio .io accanto al .com. Le persone con un indirizzo su quel dominio verranno associate all’organizzazione e i suoi dettagli verranno cercati per ogni sito web.

I siti sono elencati alla voce **Siti web**, ciascuno con l’opzione **Separa** per annullare l’unione. Le modifiche apportate in seguito all’organizzazione unita vengono mantenute.

## Email di warm-up

Le email provenienti dagli strumenti di warm-up vengono escluse e raccolte sotto «Nascosta come warm-up», con l’opzione **Annulla** per ogni dominio.
