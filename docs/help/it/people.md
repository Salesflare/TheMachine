---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: le loro pagine, i riepiloghi e le cronologie, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 0a1a726d1f6ddab6
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche se le scrivi.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località della persona, seguiti da una riga che spiega come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il mouse per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno** e la fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di lavoro o personale e se fa parte della tua famiglia o della tua Fleet, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi su cui parli con questa persona. **Slack** la apre su Slack oppure apre la tua conversazione più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, le **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come completato** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in copia. Succede anche se una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono decisioni, richieste, piani e promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito lo fa una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Se una riga è vaga, viene omessa. Se non c’è niente di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Tocca **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. Con **Lascia che lo scriva The Machine** le affidi di nuovo il riepilogo.

La preparazione alle riunioni usa questo riepilogo, ma solo le righe relative all’attività e alla sua sezione, Lavoro o Personale. Resta sulla tua Machine e il tuo team non la vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat su WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra anche le altre. Per ogni riunione, ogni partecipante è indicato una sola volta. Le riunioni con note o trascrizione riportano **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, la scheda **Team** sopra la cronologia aggiunge i contenuti condivisi dalle persone del team, indicando per ciascuno chi l’ha condiviso. **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo di testo in fondo. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è mostrato in grande in cima e ogni messaggio è una scheda, con il più recente in cima alla schermata. I messaggi più vecchi sono compressi in una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Se la conversazione è lunga, vengono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione, con **Mostra completate** per quelle concluse, le foto, i file e i link contenuti nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni elemento apre la propria pagina. Indietro ti riporta a Info sulla conversazione, nel punto in cui l’avevi lasciata, e poi alla conversazione. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che il Graph non riconosce ancora non hanno un link.

In una conversazione di gruppo, un canale o un’email inviata a più persone, in cima compare il gruppo con il suo nome (per un canale Slack, #nome), non il nome o la foto dell’ultima persona che ha scritto. Nei gruppi Telegram compare la foto del gruppo. Le informazioni elencano tutte le persone che hanno scritto nel gruppo, dalla più recente in poi, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, seleziona o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Anche una conversazione a cui non puoi rispondere da qui si apre per consentirti di leggerla, con una riga in fondo che spiega il motivo, per esempio un tuo post in un canale Slack, dato che da qui puoi rispondere solo a una persona.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito insieme a Caricamento… e a **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In cima ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli più vecchi. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per tornare in fondo.

Sul telefono, un messaggio si apre in una schermata a sé. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco, nel punto in cui l’avevi lasciato.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona accanto ai nomi permette di passare da un’opzione all’altra. Se hai più di un indirizzo, scegli **Da**. La freccia accanto a **A** mostra i campi Ccn e Oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, dietro **•••**, vengono inserite sotto il testo.

Sul computer, la risposta si apre in una scheda sotto l’ultimo messaggio, mentre la conversazione resta visibile sopra, con la tua foto accanto. I destinatari sono mostrati su una riga: selezionala per modificare A, Cc e Ccn.

Il menu in alto permette di passare da Rispondi a Rispondi a tutti e Inoltra, e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per qualche secondo.

Sul telefono, o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva la bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima alla risposta email. Sul telefono, tocca la fotocamera accanto per scattare una foto; in una chat, il campo viene spostato mentre scrivi. Puoi inviare file tramite WhatsApp ed email; le altre chat consentono solo l’invio di testo. Ogni file compare sopra il campo, con una × per rimuoverlo. Con WhatsApp puoi inviare un solo file per messaggio; il testo che scrivi viene aggiunto sotto. Con un’email puoi allegare fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Tocca la × per rimuovere un allegato.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra include **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e altre) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno le opzioni **Info sulla conversazione** e **Apri in**.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non può essere inviato, resta in un’attività, così puoi mandarlo da lì.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dalle persone del team non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. Se hai scelto tu il tipo con **Modifica**, prevale la tua scelta. Altrimenti, i contatti della tua famiglia e i tuoi amici, così come le persone che sono di famiglia o amiche per te (per esempio una moglie o un padre), sono Personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungi una persona

Seleziona **Nuova persona** in cima a Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già qualcuno di simile, il modulo lo mostra per primo, così puoi aprire quella scheda. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato alla scheda.

## Modifica una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto con te e se è un contatto di lavoro o personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo le fusioni. **Salva** applica le modifiche, **Annulla** le lascia invariate.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello presente nei messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per la persona o **Rimuovi foto**. Prima di salvarla, ritagliala: trascina l’immagine per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicare per ingrandirla o rimpicciolirla finché l’intera immagine non entra nel cerchio. Le foto grandi del telefono vengono ridotte e orientate correttamente. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, nella loro pagina ti viene chiesto se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le fonde, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. Per qualche istante la tua risposta compare sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che assomiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il nome da solo non basta mai per unire persone su due domini diversi, perché chiunque può usare lo stesso nome. Due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Se corrisponde solo il nome di battesimo ("Sam" e "Sam Lee"), serve un altro elemento: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposto di unire una persona che usa il tuo nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo su domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome di battesimo a una riunione creata da una chat, o se l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono uniti automaticamente: vengono mostrati come una domanda da valutare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta, tranne quelle che hai indicato come **Non è la stessa**. Seleziona **Annulla** subito dopo per separarle di nuovo tutte.

Per unire manualmente due persone, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. La pagina della persona unita spiega il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Elimina definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona viene rimossa, insieme a ciò che la tua Machine sa di lei: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinta** con la data e un altro suo indirizzo viene messo al primo posto. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello respinto. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa opzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo interrompe anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione interrompe anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparati per le riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova una persona, nella sua pagina compaiono anche la descrizione, la data di inizio del ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione alle riunioni, ma mostra la descrizione solo se la persona non ha una propria biografia.

Le informazioni sui tuoi contatti vengono arricchite anche da ciò che hanno già condiviso: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo professionale e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto del contatto da Salesflare, se il servizio ne conserva una. Passa il mouse sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram arrivano dalla sincronizzazione di WhatsApp e dalla connessione alle chat Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro accompagna la scheda condivisa della persona. Le foto da Contatti Google, WhatsApp, Telegram o Facebook, così come quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati una persona del tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni escludono la tua riga.

La pagina Su di te elenca i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto ha con te

I ruoli che la tua Machine ricava dai tuoi messaggi compaiono nella pagina della persona, sotto **Per te**, insieme solo alle parole che indicano il ruolo, come un titolo. Dire che una persona è il tuo commercialista o un tuo cliente non basta: serve anche qualcosa da parte tua, come messaggi o riunioni con quella persona. Non devi aspettare che ti venga chiesto. Se un ruolo è sbagliato, correggilo con **Modifica** nella pagina o con **⋯** sulla relativa riga in **Modifiche recenti**. La tua assistente impara dalle modifiche.

## Cosa sa di una persona

Le informazioni sulla persona si trovano nella sua pagina, sotto **Informazioni note**. In Apprendimento restano quelle generali. Seleziona **Aggiungi** per aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** la modifica direttamente.
- **Non riguarda questa persona** la rende di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, chiusa sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il legame tra due persone, un fatto o lo spostamento di un progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il menu **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco, **4 persone aggiornate oggi** mostra i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
