---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 39bca55947d5458d
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona all’elenco. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Graph](graph.md).

Cerca un nome oppure descrivi chi stai cercando, per esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona appare nell’elenco quando ne viene rilevato il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Il nome del servizio, come LinkedIn o Slack, non viene mai usato come nome della persona.

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o **Calendario**, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

La pagina inizia con la foto, il nome, il ruolo, l’organizzazione e la località della persona, poi una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come «proprio ora», «3 ore fa», «ieri» o «3 giorni fa»; per i contatti più vecchi viene mostrata la data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno** e la fonte da cui proviene, per esempio Google Contacts, Google Calendar, Facebook, le tue note o te: vedi [Graph](graph.md#birthday).
- **Con te**: che rapporto hai con la persona, se è un contatto di lavoro o personale e se fa parte della tua Fleet o della tua famiglia, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i file di Google Docs e Word di cui la persona è proprietaria o che ha modificato più di recente, dal più recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo su Slack oppure la tua conversazione più recente con lei.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro è in copia al suo indirizzo personale. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrisponde.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto** e poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su ciò che è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine riscrive il riepilogo quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono tralasciate; se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

Usa **Modifica** per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina la versione di The Machine.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe relative al contesto di quell’attività, Lavoro o Personale. Resta sulla tua Machine; il tuo team non la vede.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima sotto **In arrivo**, dalla più vicina; **Mostra tutti i prossimi** mostra le altre. Nelle riunioni sono indicate le persone presenti, ciascuna una sola volta. Quelle con note o trascrizione riportano **Note** o **Trascrizione**; fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando per ciascuno chi l’ha condiviso; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come conversazione, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e altri servizi simili.

Un’email a cui puoi rispondere si apre nella conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Nella conversazione email, in alto compare l’oggetto in grande e ogni messaggio è mostrato come una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono raccolti in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca il nome, la foto o lo spazio vuoto nell’intestazione di una chat o email per aprire **Info sulla conversazione**. Puoi trovarla anche sotto **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi viene evidenziato brevemente.

In Posta in arrivo, sugli schermi larghi, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome; un canale Slack, per esempio, appare come #nome. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca le persone che hanno scritto, dalla più recente, seguite dagli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Sugli schermi larghi, l’elenco resta a sinistra e la conversazione si apre accanto. Usa le frecce Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo viene indicato il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione, oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nel thread con **×** per tornare al canale. Il messaggio compare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non mostrano questi segni.

Nella visualizzazione affiancata di Posta in arrivo, la conversazione email e la risposta sono al centro del pannello. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non compare quindi nel menu **⋮**. Se apri una conversazione in una finestra separata, trovi comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi interrotta.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non compare nell’elenco attuale di Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premi Invio o la barra spaziatrice sul nome per selezionare la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione viene mostrato subito insieme a Caricamento… e a **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e l’app sotto. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre le foto si caricano. Se stai leggendo i messaggi precedenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra oppure usa il comando Indietro del telefono per tornare all’elenco da cui l’hai aperto.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere: il cursore è già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Seleziona **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure la × accanto al nome per rimuoverlo. La firma e l’email citata, che trovi dietro **•••**, vengono aggiunte sotto il testo.

Sul computer, la risposta si apre come una scheda sotto l’ultimo messaggio; la conversazione resta sopra, con la tua foto accanto alla risposta. I destinatari sono mostrati su una sola riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di scegliere Rispondi, Rispondi a tutti o Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino la elimina, con l’opzione **Annulla** disponibile per alcuni secondi.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: all’interno del campo WhatsApp o Intercom oppure in cima alla risposta email. Sul telefono, la fotocamera accanto scatta una foto; in chat, si sposta mentre scrivi. Puoi inviare file su WhatsApp, Intercom e per email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp permette di inviare un solo file per messaggio e il testo che scrivi compare sotto. Un’email o una risposta Intercom può includere fino a cinque file e richiede del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la ×.

Premi la scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra include **Info sulla conversazione**, **Apri in** l’app corrispondente, per esempio WhatsApp o Gmail, e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu include **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova nella posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione e mantiene il punto in cui eri arrivato.

Il pulsante mostra **Invio…** non appena lo premi. La conversazione resta aperta e il messaggio compare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app stessa la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Se la tua Machine deve leggere l’effetto della risposta, l’attività indica che è stata inviata e che sta controllando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare la risposta dopo aver cambiato conversazione, compare un avviso che indica che non è stata inviata. Apri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo, indicato nella loro pagina. La scelta che fai tu con **Modifica** ha la precedenza. Altrimenti, le persone della tua famiglia e i tuoi amici, e chi è per te un familiare o un amico, come una moglie o un padre, sono considerati personali, qualunque sia l’indirizzo da cui scrivono. Il tuo team non vede i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima a Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel tuo Graph esiste già una persona simile, il modulo la mostra per prima, così puoi aprire la pagina esistente. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio viene associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono, indirizzi email, che rapporto hai con la persona e se è un contatto di lavoro o personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** applica le modifiche, mentre **Annulla** le scarta.

Sul computer, se il nome è troppo lungo per l’intestazione di modifica, viene troncato con i puntini di sospensione. Passaci sopra con il puntatore oppure guarda il campo **Nome** per leggerlo per intero.

I campi di modifica usano tutta la larghezza dei contenuti della pagina. Le righe di telefono ed email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome pubblico del profilo, se disponibile. Altrimenti si chiama **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dati vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per riutilizzare il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, selezionane una trovata per la persona oppure scegli **Rimuovi foto**. Prima di salvarla, ritagliala: trascina per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicamento per ridurla finché non rientra tutta nell’inquadratura. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima a Persone compare il numero di possibili duplicati. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate definitivamente. La tua risposta resta visibile sulla coppia per qualche istante, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più casi da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example rispetto ad acmecorp.example, non viene mai proposta come la stessa persona. Inoltre, solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per associare due domini, perché chiunque può inserirlo. Due indirizzi con domini diversi vengono proposti solo se c’è un altro elemento che li collega, per esempio le stesse persone o un progetto di piccole dimensioni. Per un nome proprio soltanto, come «Sam» e «Sam Lee», serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio tra domini diversi, come «Sam» e «Sam Lee», le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio in una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona nella chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: appaiono come caso da verificare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle contrassegnate con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle due pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra persona. La pagina risultante spiega il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono eliminate: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività dei compleanni di Facebook che contiene il suo nome o indirizzo. L’eliminazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinta** con la data e viene mostrato prima un altro suo indirizzo. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo disponibile, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un rimbalzo viene registrato quando il server di posta segnala che l’indirizzo non esiste, oppure dopo 3 errori temporanei nell’arco di una settimana. Viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene recapitata.

Se un filtro nasconde una notifica di mancata consegna, il rimbalzo viene comunque registrato. La notifica non appare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella di posta e uno viene respinto, il messaggio di seguito usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non associa i due indirizzi, [un nuovo invio può indicarti quale usare](follow-ups.md).

## Ruolo e foto

Alle persone con un indirizzo aziendale vengono assegnati un ruolo, una foto, un profilo LinkedIn e una città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare questa funzione, vai in **Impostazioni**, alla voce Sicurezza: **Cerca i contatti di lavoro**.

In questo modo si disattiva anche la [ricerca web prima di una prima riunione](calendar.md#ready-for-your-meetings).

L’interruttore disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca web (vedi [Pronta per le riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova la persona, la sua pagina mostra anche la biografia, da quanto ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni; mostra la biografia solo se la persona non ne ha una.

Le Connessioni si arricchiscono con le informazioni che le app hanno già letto: un ruolo, un numero di telefono e il fuso orario da Slack; una biografia e una località da X; un titolo e una foto da LinkedIn; ruoli da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti WhatsApp e Telegram arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Quando salvi l’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo di chi non ne ha una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene inclusa nella scheda condivisa della persona. Non vengono mai condivise le foto da Google Contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**; le importazioni saltano la tua riga.

Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, alla voce Account. Per inviare i tuoi dati di contatto a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividere un contatto](share-contact.md).

## Che rapporto hai con una persona

I ruoli che la tua Machine ricava dai tuoi messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come una qualifica. Dire di essere il tuo commercialista o cliente non basta: servono anche elementi dal tuo lato, per esempio i tuoi messaggi o le riunioni con quella persona. Non ti viene chiesto di confermare. Se qualcosa non è corretto, usa **Modifica** nella sua pagina oppure **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche che fai.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; in Apprendimento vengono raccolte quelle generali. **Aggiungi** salva altre informazioni con le parole che scegli. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda questa persona** la rende di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione compressa subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** permette di intervenire direttamente: **Modifica**, **Rimuovi**, **Non riguarda questa persona** oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i relativi nomi. Vedi [Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività su quell’elemento. In un progetto, **Occupatene** lo affida interamente alla tua Machine come obiettivo verso cui lavorare (vedi [Obiettivi](dashboard.md)).
