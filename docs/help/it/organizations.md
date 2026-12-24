---
title: Organizzazioni
area: graph
summary: Le aziende presenti nei tuoi messaggi: la loro pagina, le persone e i progetti, e come aggiungerle, modificarle o unirle.
code: machine/graph/core.py, machine/people/crm.py, machine/sources/enrichment.py, dashboard.html
order: 3
translated: 7ee170ec5f4e1e4e
---
Aziende ricavate dagli indirizzi e dai nomi nei tuoi messaggi. Il settore, le dimensioni, la sede e il logo vengono cercati: vedi [Dettagli dell’organizzazione](organization-data.md).

## La pagina di un’organizzazione

È strutturata come quella di una persona: logo, nome e attività, una riga su come sei in contatto, poi **Contatto** (sito web e LinkedIn), **Con te** (cosa rappresenta per te), le persone che ci lavorano e la **Cronologia**.

I **Progetti** mostrano prima quelli aperti, ognuno con la propria fase. **Documenti** elenca i file e i link che hai scambiato con le persone dell’organizzazione, oltre ai documenti e alle note sull’organizzazione o sulle persone ([Documenti](docs.md#on-people-and-projects)). La cronologia include i messaggi delle persone, le conversazioni Intercom provenienti dal suo dominio e le attività dei suoi progetti. Vedi [Cronologia](people.md#timeline).

**Chiedi alla Fleet chi la conosce** ti aiuta a trovare un contatto tramite la tua Fleet.

## Aggiungere un’organizzazione

Seleziona **Nuova organizzazione** in alto nella sezione Organizzazioni, oppure **+** nella barra superiore sul telefono. Inserisci il nome e il sito web. Se nel tuo Graph ce n’è già una simile, il modulo te la mostra per prima, così puoi aprirla. Seleziona **Aggiungi** per aprire la nuova pagina.

Puoi eliminare un’organizzazione che hai aggiunto dal menu **⋯**, se non ci sono persone associate.

## Modificare un’organizzazione

Seleziona **Modifica** in alto per cambiare i dettagli e cosa rappresenta per te. Per cambiare il logo, selezionalo: puoi **Carica un’immagine**, sceglierne una tra quelle trovate oppure **Rimuovi foto**. Un nuovo logo si apre per intero nel cerchio di ritaglio, su sfondo bianco, così anche un logo largo ci sta. Trascina e usa lo zoom per modificarne l’inquadratura, poi seleziona **Salva**.

## Unire due organizzazioni

Le organizzazioni che sembrano doppioni vengono conteggiate in alto nella sezione Organizzazioni. Seleziona **Rivedi** per esaminarle sotto **Stessa organizzazione?**: scegli **Unisci** oppure **Non è la stessa**.

Per farlo manualmente, seleziona **⋯**, poi **Stessa organizzazione di…** nella pagina di un’organizzazione per unirla a un’altra, insieme alle persone, ai progetti e alle note.

Seleziona **Aggiungi un sito web…** per aggiungere un altro sito web, ad esempio il suo .io accanto al suo .com. Le persone con un indirizzo su quel dominio vengono associate all’organizzazione e i suoi dati vengono cercati per ogni sito web.

I siti sono elencati sotto **Siti web**, ognuno con l’opzione **Separa** per annullare l’associazione. Le modifiche successive all’organizzazione unita vengono mantenute.

## Email di warm-up

Le email provenienti dagli strumenti di warm-up vengono escluse e raccolte sotto «Nascosta come warm-up». Per ogni dominio puoi selezionare **Annulla**.
