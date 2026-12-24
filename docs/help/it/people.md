---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: machine/graph/core.py, machine/people/crm.py, machine/people/bounces.py, machine/sources/enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: ff089df6609de7a5
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, tra messaggi e riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, e ciascuno ha i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi chi stai cercando, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, servizio clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona compare nell’elenco quando ne viene riconosciuto il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Il nome del servizio, come LinkedIn o Slack, non viene mai usato al suo posto.

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, oltre a una riga che riassume i vostri contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa". Per i contatti meno recenti viene mostrata una data: passaci sopra per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un dato per chiamare o scrivere, oppure **Copia**. Qui trovi anche **Compleanno**, con la fonte dell’informazione (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il rapporto con questa persona, come contatto di lavoro o personale, e l’eventuale appartenenza alla tua Fleet o alla tua famiglia, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: file e link che vi siete scambiati, oltre a documenti e note della persona o che la riguardano, dal più recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo su Slack oppure la conversazione più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, ciò che è **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro include il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il problema continua, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

In cima alla pagina trovi alcune brevi righe su ciò che è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito lo aggiorna una volta al giorno, o entro poche ore se cambia qualcosa che le riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono escluse: se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** le restituisce il riepilogo.

La preparazione delle riunioni usa il riepilogo, ma solo le righe pertinenti all’attività, di lavoro o personale. Resta sulla tua Machine: il tuo team non la vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla voce più recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e spostamenti di progetto. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica le voci meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra anche le altre. Per ogni riunione vengono indicate le persone presenti, una sola volta ciascuna. Quelle con note o trascrizione hanno l’etichetta **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi. **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla Ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella conversazione, con il messaggio più recente espanso e **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

La conversazione email mostra l’oggetto in grande in alto e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi più vecchi sono ridotti a una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati compaiono in schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarla anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi si evidenzia brevemente.

In Posta in arrivo, sugli schermi larghi, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata a sé. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la pagina corrispondente. Il pulsante Indietro ti riporta alla conversazione e alle eventuali informazioni aperte.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome, per esempio un canale Slack come #name. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Sugli schermi larghi, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I tuoi messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando lo stato è noto. Le altre app non mostrano questi segni.

Nella vista affiancata di Posta in arrivo, la conversazione email e la risposta sono centrate nel riquadro della conversazione. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e quindi non la troverai nel menu **⋮**. Una conversazione aperta in una finestra separata continua ad avere **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove eri rimasto.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale esistente dello stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premendo Invio o Spazio sul nome, il primo comando riceve il focus. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con il messaggio Caricamento… e, se non è possibile raggiungerla, con **Riprova**.

La chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere i messaggi più vecchi. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Mentre caricano le foto, le chat restano sull’ultimo messaggio. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata a sé. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui l’hai aperto.

La risposta email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona davanti ai nomi permette di passare da una modalità all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra i campi Ccn e Oggetto. Tocca un nome per vedere il suo indirizzo oppure la × per rimuoverlo. La firma e l’email citata, dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con la possibilità di usare **Annulla** per alcuni secondi.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, l’oggetto e le prime parole dell’email a cui stai rispondendo restano sopra il testo. Toccale per leggere l’intera email. La freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom, oppure in cima a una risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in chat si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email. Le altre chat inviano solo testo. Ogni file compare sopra il campo con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi compare sotto. Un’email o una risposta Intercom accetta fino a cinque file e deve includere del testo.

Premi **Inoltra** sotto la conversazione email per inviare il messaggio a un’altra persona. Verrà inviato come nuova email, non nella conversazione originale, con l’email e i suoi allegati sotto il testo. Per rimuovere un allegato, premi la × accanto.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno **Info sulla conversazione** e **Apri in** nello stesso menu.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova nella posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, il pulsante Indietro ti riporta alla stessa conversazione e mantiene la posizione di lettura.

Dopo aver premuto il pulsante, compare **Invio…**. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Se apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che sei passato a un’altra conversazione, compare un avviso. Apri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi altro messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile programmarne l’invio, viene lasciato in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. Fa fede la tua scelta (**Modifica**). Altrimenti, i membri della tua famiglia e i tuoi amici, così come le persone per cui sei un familiare o un amico (per esempio una moglie o un padre), sono contatti personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio verrà associato al suo profilo.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il rapporto con te e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare ciò che vuoi; le note restano anche dopo un’unione. **Salva** applica le modifiche, **Annulla** le scarta.

Su computer, se un nome lungo non entra nell’intestazione di modifica, viene troncato con i puntini. Passaci sopra o guarda il campo **Nome** per vederlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe per telefono e email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome utente pubblico, se disponibile. Altrimenti è indicato come **Profilo LinkedIn**. In entrambi i casi, apre il profilo salvato.

Le tue modifiche restano anche dopo una nuova ricerca dei dati e durante **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare foto, fai clic su quella attuale e scegli **Carica un’immagine**, una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di pizzico per ingrandirla o rimpicciolirla finché non entra tutta. Le foto grandi del telefono vengono ridotte automaticamente e orientate correttamente. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la pagina chiede se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le unisce, mantenendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate. La tua scelta compare per qualche istante sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più domande.

Non viene mai proposto di unire una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto a acmecorp.example. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due domini, perché chiunque può scrivere un nome: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio soltanto ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata in una riunione prenotata da una chat, oppure l’indirizzo appartiene a una persona che già conosci e solo la persona in chat dice che è suo, ti viene chiesto se associarle. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una lista di distribuzione, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: vengono mostrati come domanda.

**Unisci tutti** unisce in una volta tutte le coppie dell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo.

Per unire due persone manualmente, aprine una, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita, sotto **Unita da**, trovi il motivo e **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la scheda, gli indirizzi, i dati trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook che contenga il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinte

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto** con la data, e gli altri suoi indirizzi vengono mostrati prima. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico, il riquadro di invio ti avvisa, ma puoi comunque inviare.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato si cancella quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì va a buon fine.

Se un filtro nasconde una notifica di mancata consegna, l’indirizzo viene comunque considerato respinto. La notifica resta fuori da Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi diversi usando la stessa casella e uno viene respinto, la risposta successiva usa il suo indirizzo funzionante e la relativa conversazione email. Anche se Persone non associa i due indirizzi, [una risposta può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono assegnati un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dati delle organizzazioni](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per trovare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare la ricerca, apri **Impostazioni** e vai a Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

L’impostazione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca sul web (vedi [Preparazione delle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni le usa, ma mostra la descrizione solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono anche con quelle già disponibili: un ruolo, un telefono e il fuso orario da Slack; una biografia e una località da X; un titolo e una foto da LinkedIn; i ruoli da Google contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti su WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene aggiunta alla scheda condivisa della persona. Non vengono mai condivise le foto da Google contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai trattati come persone nel Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il rapporto con te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Se qualcuno dice di essere il tuo commercialista o cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni con quella persona. Non è necessario che tu dia conferma. Se qualcosa non è corretto, **Modifica** nella pagina della persona lo sistema; puoi anche scegliere **⋯** sulla relativa riga in **Modifiche recenti**. The Machine impara dalle tue modifiche.

Puoi trovare le persone anche con la ricerca e in chat: chiedi, per esempio, “cosa mi ha chiesto il mio commercialista?”. Se non è ancora stato associato a nessuno, la ricerca ti chiede chi intendi e conserva qui la tua scelta. Vedi [Fare una domanda](keyboard.md#ask-a-question).

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di cambiarla direttamente.
- **Non riguarda** la persona: l’informazione torna a essere generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, aperto sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** permette di intervenire subito: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto dov’era. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Se la tua Machine ha aggiornato una persona oggi, accanto al nome nell’elenco Persone compare un piccolo punto. In cima all’elenco viene indicato **Oggi hai aggiornato 4 persone**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda. Per un progetto, **Occupatene** affida l’intero progetto alla tua Machine come obiettivo da raggiungere (vedi [Obiettivi](dashboard.md)).
