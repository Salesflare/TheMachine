---
title: Organizzazioni
area: graph
summary: Le aziende nei tuoi messaggi: la loro pagina, le persone e i progetti, e come aggiungerle, modificarle o unirle.
code: machine/graph/core.py, machine/people/crm.py, enrichment.py, dashboard.html
order: 3
translated: b23c57b79ec5ff76
---
Aziende ricavate dagli indirizzi e dai nomi nei tuoi messaggi. Settore, dimensioni, sede e logo vengono cercati automaticamente: vedi [Dettagli dell'organizzazione](organization-data.md).

## La pagina di un’organizzazione

È strutturata come quella di una persona: logo, nome e attività, una riga su come siete in contatto, poi **Contatto** (sito web e LinkedIn), **Con te** (cosa rappresenta per te), le persone che ne fanno parte e la **Cronologia**.

I **Progetti** aperti compaiono per primi, ognuno con la propria fase. **Documenti** elenca i documenti di cui le persone dell’organizzazione sono proprietarie o che hanno modificato per ultime ([Documenti](docs.md#on-people-and-projects)). La cronologia include i messaggi delle persone, le conversazioni su Intercom provenienti dal suo dominio e gli aggiornamenti dei suoi progetti. Vedi [Cronologia](people.md#timeline).

**Chiedi a Fleet chi la conosce** trova un modo per entrare in contatto tramite la tua Fleet.

## Aggiungere un’organizzazione

Seleziona **Nuova organizzazione** in cima alla pagina Organizzazioni, oppure **+** nella barra superiore sul telefono. Inserisci un nome e il sito web. Se nel tuo Graph ce n’è già una simile, il modulo te la mostra per prima, così puoi aprire quella. **Aggiungi** apre la nuova pagina.

Puoi eliminare un’organizzazione che hai aggiunto dal menu **⋯**, se non ci sono persone al suo interno.

## Modificare un’organizzazione

Seleziona **Modifica** in alto per cambiare i dettagli e cosa rappresenta per te. Per cambiare il logo, selezionalo: puoi **Carica un’immagine**, sceglierne una trovata per l’organizzazione o **Rimuovi foto**. Il nuovo logo si apre per intero nel cerchio di ritaglio, su sfondo bianco, così anche un logo largo può adattarsi. Trascinalo e ingrandiscilo per modificarlo, poi seleziona **Salva**.

## Unire due organizzazioni

Le organizzazioni che sembrano doppioni vengono conteggiate in cima alla pagina Organizzazioni. Seleziona **Rivedi** per esaminarle sotto **Stessa organizzazione?**: **Unisci** o **Non è la stessa**.

Per unirle tu, nel menu **⋯** della pagina di un’organizzazione seleziona **Stessa organizzazione di…**. L’organizzazione diventerà parte dell’altra, insieme alle sue persone, ai suoi progetti e alle sue note.

**Aggiungi un sito web…** aggiunge un altro sito, per esempio il dominio .io accanto al .com. Le persone con un indirizzo su quel dominio vengono aggiunte all’organizzazione e i dettagli vengono cercati per ogni sito web.

I siti sono elencati sotto **Siti web**, ognuno con l’opzione **Separa** per annullare l’unione. Le modifiche successive all’organizzazione unita vengono mantenute.

## Email di warm-up

Le email degli strumenti di warm-up vengono escluse e raccolte sotto «Nascosta come warm-up», con **Annulla** per ogni dominio.
