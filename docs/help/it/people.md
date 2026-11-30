---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 4345240fa1c6e114
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e il luogo della persona, e una riga su come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente appare come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno** e la sua origine (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto ha con te, se è un contatto di Lavoro o Personale e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack o apre la chat Slack più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, gli **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in copia. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e corrispondono l’azienda o il cognome.

Se appare **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Alcune brevi righe in cima alla pagina di una persona: decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data, con il numero di messaggi, e si aprono insieme.

**Modifica** il testo come preferisci. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** le restituisce il compito.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative all’ambito dell’attività, Lavoro o Personale. Rimane sulla tua Machine; il tuo team non può vederla.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi precedenti.

Le riunioni future sono in cima, nella sezione **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, ciascuna una sola volta. Quelle con note o trascrizione hanno l’etichetta **Note** o **Trascrizione**. Selezionala per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la Cronologia mostra i contenuti condivisi dai colleghi e indica chi li ha condivisi; **Miei** mostra solo i tuoi.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. Fa fede la tua scelta (**Modifica**). Altrimenti, i membri della tua famiglia e i tuoi amici, e i familiari o amici per te (una moglie, un padre), sono classificati come Personale, indipendentemente dall’indirizzo usato per scriverti. Il tuo team non vede mai i contatti Personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima a Persone, oppure **+** nella barra superiore del telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprirla invece di aggiungerla. **Aggiungi** apre la nuova pagina.

La persona che aggiungi rimane nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio la collega alla tua rete.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, rapporto con te e tipo, Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note rimangono anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Le modifiche rimangono anche quando i dettagli vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, selezionala: **Carica un’immagine**, scegli una foto trovata per quella persona oppure **Rimuovi foto**. La foto rimane sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e Persone le mostra sotto **Stessa persona?**. **Unisci** le associa, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo permanente. La risposta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare persone di due domini diversi, perché chiunque può inserirlo. Due indirizzi di domini diversi vengono proposti per l’unione solo se c’è un altro collegamento, per esempio se le persone sono le stesse o se lavorano a un piccolo progetto. Un nome proprio da solo ("Sam" e "Sam Lee") richiede più elementi: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio e c’è una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi ma solo chi partecipa alla chat dice che è suo, ti viene chiesto di decidere. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo il nome non vengono associati automaticamente: vengono mostrati come una domanda.

**Unisci tutti** associa in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo.

Per associare due persone manualmente, apri una delle due, seleziona **⋯**, poi **Stessa persona di…** e scegli l’altra. La pagina della persona associata mostra il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono rimangono, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività dei compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non recapitata

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo mostra **Non recapitata** con la data e un altro suo indirizzo viene messo al primo posto. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta indica che l’indirizzo non esiste, oppure dopo 3 errori temporanei nell’arco di una settimana. Il contrassegno scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata vengono cercati solo il nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così si interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione interrompe anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparazione delle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni, la pagina mostra anche la descrizione personale, da quanto tempo la persona ha il ruolo attuale e i due ruoli precedenti. Le preparazioni le usano a loro volta; la descrizione personale viene inclusa solo se la persona non ha una biografia propria.

Le Connessioni si arricchiscono anche di informazioni già lette: un ruolo, un numero di telefono e il fuso orario da Slack, una biografia e un luogo da X, un titolo e una foto da LinkedIn, ruoli dai Contatti Google e da Salesflare, e la foto di un contatto da Salesflare se Salesflare ne conserva una. Passa il mouse sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram arrivano tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo delle persone senza foto quando la salvi ([Routine](routines.md)). Tutto rimane sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro accompagna la scheda condivisa della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non rappresentano mai una persona nel tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e indica da dove proviene ciascuno. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto ha con te

I ruoli che la tua Machine rileva nei messaggi appaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche qualcosa che provenga da te, come i tuoi messaggi o le tue riunioni con quella persona. Non devi confermare nulla. Se c’è un errore, correggilo con **Modifica** nella pagina oppure con **⋯** sulla riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona sono nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la modifica direttamente.
- **Non riguarda** la persona e la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione chiusa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un’informazione o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine ha un piccolo punto nell’elenco Persone e la voce **Aggiornate 4 persone oggi** in cima all’elenco ne indica i nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
