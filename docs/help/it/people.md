---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 1ca010870b5fd7a7
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le scrivi.

## Pagina di una persona

In cima trovi la foto, il nome, il ruolo, l’organizzazione e la località, oltre a una riga che riassume il rapporto con questa persona ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con formule come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più datati viene mostrata la data. Passaci sopra il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un recapito per chiamare o scrivere, oppure **Copia**. Qui trovi anche la sua data di **Compleanno** e la relativa fonte (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che rapporto avete, se è un contatto di Lavoro o Personale e la tua Fleet di famiglia o di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri servizi in cui vi sentite. **Slack** apre il profilo su Slack oppure la conversazione più recente che avete avuto su Slack.
- Le **Persone** e i **Progetti** a cui partecipa, gli **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che si tratta della stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche se una persona con cui chatti prenota una chiamata dal link che le hai inviato lì e la sua azienda o il suo cognome corrisponde.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, domande, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito le aggiorna una volta al giorno; se cambia qualcosa di importante, per esempio una nuova scadenza o una richiesta ritirata, lo fa entro poche ore.

Le righe vaghe vengono omesse; se non c’è niente di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il relativo conteggio, e si aprono insieme.

Puoi **Modifica**re il riepilogo per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

La preparazione delle riunioni usa questo riepilogo, ma solo le righe relative a quel tipo di attività (Lavoro o Personale). Rimane sulla tua Machine e il team non può vederla.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, ordinata dalla più recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione sono indicate le persone presenti, una sola volta ciascuna. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**. Toccale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. Nella pagina, **Team** sopra la Cronologia mostra anche ciò che hanno condiviso i compagni del team, indicando la fonte di ogni elemento. **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre nella chat stessa, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività. In fondo trovi il campo in cui scrivere. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e altri servizi simili.

Un’email a cui puoi rispondere si apre nella relativa conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in cima e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il nome del mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati in schede che puoi aprire o scaricare.

Tocca il nome, la foto o lo spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovare questa opzione anche sotto **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi viene evidenziato brevemente.

In Posta in arrivo, su uno schermo largo, Info sulla conversazione si apre accanto alla conversazione. Sul telefono, si apre in una schermata a sé. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il numero o l’indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività (con **Mostra completate** per quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Ogni elemento apre la propria pagina e Indietro ti riporta alla conversazione e a tutte le informazioni che avevi aperto. Anche il nome del mittente in una conversazione email apre la sua pagina. Le persone che il Graph non ha ancora riconosciuto vengono mostrate senza link.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in cima; un canale Slack, per esempio, appare come #nome. I gruppi di WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente in poi, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo, l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il messaggio compare in fondo.

I messaggi WhatsApp che hai inviato mostrano [i segni di spunta di consegna e lettura](whatsapp.md#what-it-reads) accanto all’ora. Le altre app non mostrano questi segni.

Nella vista affiancata di Posta in arrivo, la conversazione email e la risposta sono centrate nel pannello della conversazione. Se c’è abbastanza spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non compare nel menu **⋮**. Una conversazione aperta in una finestra separata continua ad avere **Info sulla conversazione** nel menu.

Se l’unico nome disponibile proviene dalla parte di un indirizzo email che precede @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph conosce già la persona, viene mostrato il nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento… e, se non è possibile raggiungerla, con **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In cima trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre vengono caricate le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata a sé. Tocca la freccia indietro in alto a sinistra oppure usa il tasto Indietro del telefono per tornare all’elenco, nel punto in cui l’avevi lasciato.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere; il cursore si trova già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il relativo indirizzo oppure tocca la × accanto al nome per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora sopra e la tua foto accanto. I destinatari sono mostrati su una riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e contiene **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino la elimina, con la possibilità di **Annulla**re per alcuni secondi.

Sul telefono, oppure dopo aver scelto **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp oppure in cima a una risposta email. Sul telefono, la fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file con WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo con una × per rimuoverlo. WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email può contenere fino a cinque file.

Premi **Inoltra** sotto la conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con l’email originale e i suoi allegati sotto il tuo testo. Tocca la × di un allegato per rimuoverlo.

Premi il simbolo scintilla (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviato nulla finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e altre) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere, il menu contiene **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è contrassegnato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione si trova nella posta in arrivo. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui provieni.

Dopo aver premuto Invia, la conversazione resta aperta e il messaggio compare subito in basso a destra, con la dicitura "Invio…" finché non viene spedito. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio resta nella conversazione anche quando la riapri, prima che l’app si sincronizzi.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi altro messaggio inviato. Se non è possibile programmare **Invia più tardi** o inoltrare il messaggio, questo resta in un’attività da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Riunioni, notifiche e messaggi condivisi dai compagni del team non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al tipo indicato nella loro pagina. La scelta che hai fatto tu (**Modifica**) ha la precedenza. In caso contrario, la tua famiglia e i tuoi amici, così come le persone che sono tue familiari o amiche (una moglie, un padre), vengono considerate personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima alla sezione Persone oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio la collega automaticamente.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo aver usato **Unisci** e **Annulla**. Svuota un campo per ripristinare il valore trovato automaticamente. Se cancelli il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvare, ritaglia la foto: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il gesto di pizzicare per ingrandirla o rimpicciolirla finché non rientra tutta nell’inquadratura. Le foto grandi scattate con il telefono vengono ridimensionate e orientate correttamente. **Salva** mostra subito la nuova foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la pagina chiede se si tratta della stessa persona e in cima alla sezione Persone indica quante possibili duplicazioni ci sono. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La risposta compare per un po’ sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più dubbi da risolvere.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example invece di acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per unire due persone di domini diversi, perché chiunque può usare un nome qualsiasi. Due indirizzi di domini diversi vengono proposti per l’unione solo se c’è un altro elemento che li collega, per esempio le stesse persone o un progetto di piccole dimensioni. Per collegare un nome proprio da solo ("Sam" e "Sam Lee") serve un elemento in più, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome ma un indirizzo che non è tuo non viene mai proposta per l’unione. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio ma i domini sono diversi, per esempio "Sam" e "Sam Lee", le persone vengono proposte per l’unione solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona che ha prenotato una riunione da una chat, oppure se l’indirizzo appartiene a una persona che conoscevi già e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai unito alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono uniti automaticamente: vengono mostrati come un dubbio da risolvere.

**Unisci tutti** unisce tutte le coppie nell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. Usa subito **Annulla** per separarle di nuovo.

Per unire due persone manualmente, apri la pagina di una, poi scegli **⋯**, **Stessa persona di…** e l’altra persona. Nella pagina della persona unita, sotto **Unita da**, trovi il motivo dell’unione e l’opzione **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi due e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook che contiene il suo nome o indirizzo. Non puoi annullare questa operazione.

## Email respinte

Quando un’email inviata a una persona viene respinta, il suo indirizzo viene contrassegnato come **Respinto**, con la data, e un suo altro indirizzo viene messo al primo posto. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo disponibile, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’indicazione viene rimossa quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati ruolo, foto, profilo LinkedIn e città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per cercare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così disattivi anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima della prima riunione e la ricerca sul web (vedi [Preparati per le riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni, ma mostra la descrizione solo se la persona non ha una biografia propria.

Le Connessioni si arricchiscono con le informazioni già lette dai servizi: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Google contacts e Salesflare; e la foto di un contatto da Salesflare, se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei profili WhatsApp e Telegram delle persone arrivano dalla sincronizzazione di WhatsApp e dalla connessione delle chat Telegram: puoi cercare fino a 50 foto al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Quando salvi un’importazione dei compleanni di Facebook, viene aggiunta la foto del profilo delle persone senza foto ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene inclusa nella scheda condivisa della persona. Non vengono condivise le foto da Google contacts, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel tuo Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un compagno del team o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che rapporto avete

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, insieme alle parole che indicano il ruolo, come un titolo. Dire che una persona è il tuo commercialista o cliente non basta: serve anche qualcosa da parte tua, come messaggi o riunioni con quella persona. Non devi confermare niente. Se un’informazione è sbagliata, puoi correggerla con **Modifica** nella sua pagina oppure con **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento contiene quelle generali. Usa **Aggiungi** per aggiungerne una con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di cambiarla direttamente.
- **Non riguarda** la persona: l’informazione torna a essere generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione comprimibile subito sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o uno spostamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se un’informazione è sbagliata, puoi correggerla direttamente dal menu **⋯** della relativa riga: scegli **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le restanti.

Se la tua Machine ha aggiornato una persona oggi, nell’elenco Persone compare un piccolo punto accanto al suo nome e in cima all’elenco appare la dicitura **4 persone aggiornate oggi**, con i relativi nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, organizzazione o progetto, crea un’attività che la riguarda.
