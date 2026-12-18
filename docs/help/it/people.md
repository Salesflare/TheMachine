---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: aaae2a1752631a1b
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, a partire dai tuoi messaggi e riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco non appena viene rilevato il suo nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Non viene mai usato il nome del servizio (LinkedIn, Slack).

## Pagina di una persona

Usa **‹ Posta in arrivo** per tornare alla conversazione da cui hai aperto la pagina. Altrimenti, **‹ Persone** torna all’elenco delle persone. Lo stesso link compare su computer e telefono.

In alto trovi la foto, il nome, il titolo, l’organizzazione e il luogo della persona, oltre a una riga che descrive il vostro rapporto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno** e la relativa fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Graph](graph.md#birthday).
- **Con te**: il tipo di rapporto, come contatto di Lavoro o Personale, e l’appartenenza alla tua Fleet o alla tua famiglia, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per l’invito si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più recente al meno recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con la persona. **Slack** apre il suo profilo su Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (le promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che si tratta della stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in Cc. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrisponde.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, piani e promesse, con il nome di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che la riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono omesse; se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per scriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative a quel tipo di attività, Lavoro o Personale. Resta sulla tua Machine: il team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e i relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e cambiamenti ai progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Una riunione indica chi vi ha partecipato, con ogni persona elencata una sola volta. Se ha note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia mostra anche ciò che hanno condiviso i tuoi colleghi, con l’indicazione della fonte per ogni elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo per scrivere in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e simili.

Un’email a cui puoi rispondere si apre nella relativa conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è in grande in alto e ogni messaggio è mostrato in una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono compressi in una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati compaiono in schede che puoi aprire o scaricare.

Tocca il nome, la foto o lo spazio vuoto nell’intestazione di una chat o email per aprire **Info sulla conversazione**. Puoi trovarla anche sotto **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi viene evidenziato per un momento.

Nella Posta in arrivo su uno schermo ampio, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre a schermo intero. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la relativa pagina. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca le persone di cui sono stati rilevati messaggi, dalla più recente in poi, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo ampio l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per pubblicare nella conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il messaggio compare in fondo dopo che premi **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono al centro del pannello. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra, quindi non la trovi nel menu **⋮**. Una conversazione aperta in una finestra separata ha comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è la parte dell’indirizzo email prima di @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto di chi ha inviato un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione con @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per continuare a leggere da dove avevi interrotto.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non è nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il focus passa alla prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito insieme a Caricamento… e, se non è possibile raggiungerla, a **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto compaiono la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi più vecchi quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre a schermo intero. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui l’avevi aperto.

Una risposta email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore nel campo del testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto ad **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il relativo indirizzo oppure tocca × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, mentre la conversazione resta sopra, con la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra intera.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino la elimina e per alcuni secondi puoi usare **Annulla**.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto permette di scattare una foto; in una chat, si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; le altre chat permettono di inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp consente un file per messaggio e il testo che scrivi compare sotto. Un’email o una risposta Intercom può includere fino a cinque file e deve contenere del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi la scintilla (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno **Info sulla conversazione** e **Apri in**.

Nella Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è indicato con una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione si trova nella Posta in arrivo. Apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene la posizione di lettura.

Il pulsante mostra **Invio…** appena lo premi. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per ritentare. La risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, nell’attività compare un messaggio che conferma l’invio e indica che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che hai cambiato conversazione, compare un avviso che dice che non è stata inviata. Riapri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi altro messaggio che invii. Se una bozza con **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La scelta che fai (**Modifica**) ha la precedenza. Altrimenti, i tuoi familiari e amici, e chi è tuo familiare o amico (una moglie, un padre), sono considerati contatti personali, indipendentemente dall’indirizzo da cui ti scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima a Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella scheda. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio verrà associato alla scheda.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Su computer, se il nome è troppo lungo per l’intestazione di modifica, viene troncato con puntini di sospensione. Passaci sopra con il puntatore oppure controlla il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe per telefono ed email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra l’handle pubblico, se disponibile. Altrimenti, è indicato come **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello rilevato nei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di avvicinamento o allontanamento delle dita per regolare lo zoom, finché l’intera foto rientra. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina chiede se si tratta della stessa persona e in cima a Persone viene mostrato il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le riunisce, con tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La risposta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare persone con domini diversi, perché chiunque può scriverlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto di dimensioni ridotte. Se corrisponde solo il nome («Sam» e «Sam Lee»), serve qualcos’altro: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non ti appartiene. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se l’unica corrispondenza tra domini diversi è il nome («Sam» e «Sam Lee»), le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome in una riunione creata da una chat, oppure se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti verrà chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono proposti per la verifica.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Puoi usare subito **Annulla** per separarle di nuovo.

Per unire due persone manualmente, apri una delle loro pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. La pagina della persona risultante indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la coinvolgono restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività sui compleanni di Facebook che contenga il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinta

Quando un’email inviata a qualcuno viene respinta, accanto al suo indirizzo compare **Respinto** con la data, e un altro suo indirizzo viene mostrato per primo. Se è noto un altro indirizzo, le nuove bozze non verranno inviate a quello respinto. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque inviare.

Un indirizzo risulta respinto quando il server di posta dice che non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

Se un filtro nasconde una notifica di mancata consegna, l’indirizzo risulta comunque respinto. La notifica non compare nella Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella e uno dei due viene respinto, un messaggio successivo usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non associa i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Titolo professionale e foto

Per le persone con un indirizzo aziendale vengono cercati titolo professionale, foto, profilo LinkedIn e città, come per i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per le foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Così si disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparazione delle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, la pagina mostra anche la descrizione, da quando la persona ricopre il ruolo attuale e i due ruoli precedenti. Le usa anche la preparazione delle riunioni; la descrizione viene inclusa solo se la persona non ha una biografia.

I dettagli dei tuoi contatti si arricchiscono anche con le informazioni che hanno già letto: titolo, telefono e fuso orario da Slack, biografia e luogo da X, titolo e foto da LinkedIn, titoli professionali da Google Contacts e Salesflare, e la foto di un contatto da Salesflare se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti WhatsApp e Telegram vengono acquisite tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. I gruppi WhatsApp condividono lo stesso limite giornaliero. L’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha ancora una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale viene inclusa nel profilo condiviso della persona. Non vengono mai condivise le foto di Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi recapiti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto con te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni con questa persona. Non serve che tu confermi. Se un ruolo è sbagliato, **Modifica** nella pagina della persona lo corregge; in alternativa, usa **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Informazioni che conosce su una persona

Le informazioni su una persona sono nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** permette di inserire altre informazioni con parole tue. Ogni informazione ha un menu:

- **Modifica** la aggiorna direttamente.
- **Non riguarda** la persona e la riporta tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha cambiato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il menu **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone; in cima all’elenco compare anche **4 persone aggiornate oggi** con i loro nomi. Vedi [Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
