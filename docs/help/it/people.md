---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungerle, modificarle, unire o eliminare.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: f40f59208092ad35
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, tra messaggi e riunioni. Newsletter, ricevute e altre comunicazioni automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto **Mittenti nascosti**, in fondo all’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## Pagina di una persona

In cima trovi la sua foto, il nome, il ruolo, l’organizzazione e la località, poi una riga che riassume i vostri contatti («Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott»). Il contatto più recente è indicato con «proprio ora», «3 ore fa», «ieri» o «3 giorni fa», mentre quelli meno recenti mostrano una data. Passaci sopra il cursore per vedere la data esatta. Più sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il tipo di rapporto, un contatto di Lavoro o Personale, e la tua Fleet di famiglia o Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui vi sentite. **Slack** apre la persona in Slack o la chat più recente che avete su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio se un’email di lavoro è in copia al suo indirizzo personale. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le aggiorna quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito le aggiorna una volta al giorno, ma entro poche ore se cambia qualcosa che le riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono incluse. Se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla sua fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Tocca **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il riepilogo scritto da The Machine.

La preparazione delle riunioni usa queste informazioni, ma solo le righe relative allo stesso ambito dell’attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine, il team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente. Include email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione trovi chi ha partecipato, una sola volta per persona. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**. Selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, tocca **Team** sopra la Cronologia per aggiungere le informazioni condivise dai colleghi. Ogni elemento indica chi l’ha condiviso. **Miei** mostra solo le tue informazioni.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. **Rispondi**, in fondo, crea un’attività per rispondere e allega il messaggio, proprio come fa **Nuova attività**. La risposta viene preparata lì, nell’account e nell’app da cui è arrivato il messaggio, e viene inviata solo quando premi **Invia** nell’attività. Sui messaggi che hai inviato tu, l’opzione si chiama **Ricontatta**.

Se il messaggio è già allegato a un’attività, tocca **Apri** nella nota per aprirla. Non ne viene creata un’altra. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno l’opzione **Rispondi**.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La scelta che fai tu (**Modifica**) ha la priorità. In caso contrario, i familiari e gli amici, e chi è un familiare o un amico per te (come una moglie o un padre), sono classificati come Personale, indipendentemente dall’indirizzo da cui scrivono. Il team non può vedere i contatti personali.

## Aggiungi una persona

Tocca **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la scheda esistente. Tocca **Aggiungi** per aprire la nuova pagina.

Le persone che aggiungi restano nell’elenco anche se non hanno ancora messaggi. Il loro primo messaggio viene associato alla scheda.

## Modifica una persona

Tocca **Modifica** in cima alla pagina per cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve per annotare quello che vuoi ricordare. Le note vengono mantenute anche quando unisci le schede. Tocca **Salva** per salvare le modifiche o **Annulla** per lasciarle come sono.

Le modifiche restano anche quando i dati vengono cercati di nuovo, e dopo aver usato **Unisci** o **Annulla**. Svuota un campo per ripristinare il valore trovato automaticamente. Se cancelli il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, selezionala e poi scegli **Carica un’immagine**, una foto trovata per la persona o **Rimuovi foto**. La foto resta sulla tua Machine.

## Unisci due persone

Quando due schede potrebbero appartenere alla stessa persona, la pagina ti chiede se si tratta della stessa persona e in cima alla sezione Persone mostra il numero di possibili doppioni. Tocca **Rivedi** per visualizzarli sotto **Stessa persona?**. **Unisci** combina le schede e conserva messaggi, note, ruoli e progetti. **Non è la stessa** le tiene separate in modo permanente. La tua risposta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example invece di acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire due persone con domini diversi, perché chiunque può inserirlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro elemento che li collega, come le stesse persone o un progetto di piccole dimensioni. Per un solo nome («Sam» e «Sam Lee») serve un altro riscontro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome («Sam» e «Sam Lee») e i domini sono diversi, le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di una riunione prenotata da una chat, o se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona in chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono da quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: vengono mostrati come coppia da verificare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle schede, poi tocca **⋯**, **Stessa persona di…** e scegli l’altra persona. Nella pagina della scheda unita trovi i motivi sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Elimina una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati automaticamente, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività per i compleanni di Facebook che include il suo nome o indirizzo. L’operazione non si può annullare.

## Email non recapitata

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo mostra **Non recapitata** e la data. Un altro suo indirizzo viene messo in cima, se disponibile. Le nuove bozze non vengono mai inviate all’indirizzo non recapitato se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta non recapitata se il server di posta indica che l’indirizzo non esiste, o dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona ti scrive di nuovo da quell’indirizzo o quando riesci a inviare un’email a quell’indirizzo.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash del loro indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

In questo modo si disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca sul web. Vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings).

Se la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione personale, la data d’inizio del ruolo attuale e i due ruoli precedenti. Queste informazioni vengono usate anche per la preparazione, ma la descrizione personale solo se la persona non ha una biografia propria.

I tuoi contatti si arricchiscono con le informazioni che hanno già condiviso: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Google contacts e Salesflare; e la foto di un contatto da Salesflare, se è salvata lì. Passa il cursore sulla riga sotto il nome per vedere da dove provengono le informazioni.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono sincronizzate tramite la connessione di sincronizzazione WhatsApp e quella delle chat Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo delle persone che non ne hanno una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

In un [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene aggiunta alla scheda condivisa della persona. Le foto da Google contacts, WhatsApp, Telegram o Facebook, e quelle che hai cambiato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre associati a te, mai a una persona del tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre la sezione **Su di te**. Le importazioni ignorano la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto ha con te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, per esempio un titolo. Dire di essere il tuo commercialista o cliente non basta: servono anche elementi dal tuo lato, come i tuoi messaggi o le riunioni che avete fatto. Non è necessario che tu confermi. Se qualcosa non va, **Modifica** nella pagina corregge il ruolo, oppure puoi selezionare **⋯** sulla relativa riga in **Modifiche recenti**. La tua assistente impara dalle tue modifiche.

## Cosa sa di una persona

I fatti relativi a una persona si trovano nella sua pagina, sotto **Informazioni note**. La sezione Apprendimento conserva le informazioni generali. Tocca **Aggiungi** per aggiungere un fatto con parole tue. Ogni fatto ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** la persona lo trasforma di nuovo in un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

La sezione **Modifiche recenti**, chiusa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un aggiornamento di un progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, usa **⋯** per modificarla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto a com’era. Vengono mostrate tre righe; **Mostra altro** apre le restanti.

Una persona aggiornata oggi dalla tua Machine ha un piccolo punto nell’elenco Persone. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
