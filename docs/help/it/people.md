---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 8a3b40c9b8cc4b79
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, tra messaggi e riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Si trovano in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Usa **‹ Posta in arrivo** per tornare alla conversazione da cui hai aperto la pagina. Altrimenti, **‹ Persone** ti riporta all’elenco delle persone. Il link è lo stesso su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, più una riga che indica come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa". Per i contatti meno recenti viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Più sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email della persona. Tocca un elemento per chiamarla o scriverle, oppure **Copia**. Qui trovi anche il suo **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Graph](graph.md#birthday).
- **Con te**: il tipo di rapporto, contatto di lavoro o personale, e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per l’invito si trova sotto lo stato.
- **Documenti**: i file di Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più nuovo al meno recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri servizi in cui parli con la persona. **Slack** apre la persona in Slack o la conversazione più recente che avete avuto su Slack.
- Le **Persone** e i **Progetti** di cui fa parte, le **In sospeso tra voi** (promesse reciproche, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in copia. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune righe brevi che indicano cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo aggiorna quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data e indicano il numero di messaggi. Si aprono tutti insieme.

Usa **Modifica** per riscriverlo come preferisci. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** gli affida di nuovo il riepilogo.

Le preparazioni per le riunioni lo usano, ma includono solo le righe relative al lato dell’attività (Lavoro o Personale). Il riepilogo resta sulla tua Machine: il tuo team non lo vede.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione vengono indicate le persone presenti, una sola volta ciascuna. Se ci sono note o una trascrizione, viene mostrato **Note** o **Trascrizione**; selezionalo per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina di una persona, **Team** sopra la cronologia aggiunge i contenuti condivisi dai colleghi e indica chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività. In basso trovi il campo di testo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con **A** e **Oggetto** già compilati.

La conversazione email mostra l’oggetto in grande in alto e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati in schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, il controllo che premi si illumina brevemente.

Nella Posta in arrivo su uno schermo grande, le info sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata a parte. Scorri verso il basso per vedere le sezioni successive.

Le info sulla conversazione mostrano con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (usa **Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e a tutte le info che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le info sulla conversazione elencano prima le persone che hanno scritto, dalla più recente alla meno recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

Nella Posta in arrivo, seleziona una riga o premi Invio per aprire la conversazione allo stesso modo. Su uno schermo grande, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure seleziona **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il messaggio compare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono centrate nel riquadro della conversazione. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non la trovi nel menu **⋮**. Se apri una conversazione in una finestra separata, **Info sulla conversazione** resta disponibile nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima della @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è presente un nome noto, viene mostrato quello.

Seleziona il nome o la foto di chi ha inviato un messaggio in chat, un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure una menzione con @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per continuare a leggere da dove ti eri fermato.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non compare nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il focus passa alla prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione appare subito con Caricamento… e, se non è possibile raggiungerla, viene mostrato **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno, seleziona **Nuovi messaggi** per passare in fondo.

Sul telefono, un messaggio si apre in una schermata a parte. Tocca la freccia Indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui hai aperto la conversazione.

Una risposta email ha l’aspetto di una risposta di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Se hai più indirizzi, scegli **Da**. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio. La conversazione resta sopra e la tua foto compare accanto alla risposta. I nomi sono mostrati su un’unica riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di scegliere Rispondi, Rispondi a tutti o Inoltra. Contiene anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono o dopo aver selezionato **Apri in una finestra separata**, la freccia Indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** dal menu ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, tocca la fotocamera accanto per scattare una foto; in una chat, si sposta mentre scrivi. Puoi inviare file tramite WhatsApp, Intercom ed email. Nelle altre chat puoi inviare solo testo. Ogni file appare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella conversazione, con l’email e i suoi allegati sotto il testo. Rimuovi un allegato con la relativa ×.

Premi l’icona con la scintilla (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** per aprire l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere trovi **Info sulla conversazione** e **Apri in**.

Nella Posta in arrivo e in una finestra della conversazione, **Info sulla conversazione** è indicato con una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione si trova nella Posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui hai aperto la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene il punto in cui stavi leggendo.

Dopo aver premuto Invia, la conversazione resta aperta e il messaggio compare subito in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione quando la riapri, anche prima che l’app completi la sincronizzazione.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile programmare **Invia più tardi** o inoltrare un messaggio, questo resta in un’attività e puoi inviarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al tipo indicato nella loro pagina. Se scegli tu il tipo (**Modifica**), prevale la tua scelta. Altrimenti, i tuoi familiari e amici, e le persone che consideri familiari o amici (una moglie, un padre), sono considerati personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la scheda esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato alla sua scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo un’unione. **Salva** conferma le modifiche, **Annulla** le scarta.

Su computer, se il nome è troppo lungo per entrare nell’intestazione di modifica, viene troncato con i puntini di sospensione. Passaci sopra con il mouse o guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe del telefono e dell’email lasciano spazio al pulsante per rimuoverle.

In **Contatto**, il link a LinkedIn mostra il nome pubblico della persona, se disponibile. Altrimenti compare **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il pizzico per ridurre lo zoom finché l’immagine non entra tutta. Le foto grandi scattate con il telefono vengono ridotte automaticamente e orientate correttamente. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, nella loro pagina viene chiesto se si tratta della stessa persona e in cima alla sezione Persone viene mostrato il numero di possibili duplicati. **Rivedi** apre le schede sotto **Stessa persona?**. **Unisci** le unisce, inclusi tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo definitivo. Per un po’, la coppia mostra la tua scelta, poi scompare dall’elenco. L’elenco scompare quando non restano altre coppie da esaminare.

Una persona con un indirizzo che somiglia soltanto a quello di una persona che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due persone di domini diversi, perché chiunque può scriverlo. Due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio soltanto ("Sam" e "Sam Lee") serve altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio in domini diversi, come "Sam" e "Sam Lee", i nomi vengono proposti solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona in una riunione prenotata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale accomunati solo dal nome non vengono uniti automaticamente: vengono mostrati come possibile corrispondenza.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle tutte.

Per unire due persone manualmente, aprine una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona unita, **Unite da** indica il motivo. Usa **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona viene rimossa insieme a tutte le informazioni che la tua Machine ha su di lei: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che riporta il suo nome o indirizzo. Non puoi annullare questa operazione.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto** con la data. Se è noto un altro indirizzo, viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’indicazione viene rimossa quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene recapitata.

## Ruolo e foto

Per chi ha un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome e il dominio dell’azienda. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così facendo, viene disattivata anche la [ricerca sul Web prima della prima riunione](calendar.md#ready-for-your-meetings).

L’opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca sul Web (vedi [Preparati alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, nella pagina della persona compaiono anche la descrizione personale, la data in cui ha iniziato il ruolo attuale e i due ruoli precedenti. Anche le preparazioni le usano; la descrizione personale viene inclusa solo se la persona non ha una biografia propria.

I tuoi contatti si arricchiscono con le informazioni che hanno già condiviso: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Google Contacts e Salesflare; foto dei contatti da Salesflare, se il servizio ne conserva una. Passa il mouse sulla riga sotto il nome per vedere da dove proviene l’informazione.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone vengono aggiunte tramite la sincronizzazione di WhatsApp e il collegamento alle chat Telegram: fino a 50 ricerche al giorno per servizio, solo per persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che ne è sprovvista quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, al profilo condiviso di una persona viene aggiunta una copia ridotta della foto di lavoro. Non vengono mai condivise foto provenienti da Google Contacts, WhatsApp, Telegram o Facebook, né le foto che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Un’importazione esclude la tua riga.

La sezione Su di te elenca i tuoi indirizzi e indica da dove provengono. Modificali in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto hai con le persone

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni. Non devi confermare nulla. Se un’informazione è sbagliata, correggila con **Modifica** nella pagina della persona o con **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni sulle persone si trovano nella loro pagina, sotto **Informazioni note**; la sezione Apprendimento contiene quelle generali. Usa **Aggiungi** per aggiungerne una con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona e la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile sopra la cronologia di una persona, organizzazione o progetto, elenca le informazioni che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla dal menu **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Se la tua Machine ha aggiornato una persona oggi, nell’elenco Persone compare un puntino. In cima all’elenco viene mostrato anche **4 persone aggiornate oggi**, con i relativi nomi. Vedi [Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, un’organizzazione o un progetto, crea un’attività che li riguarda.
