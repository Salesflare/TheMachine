---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: machine/graph/core.py, machine/people/crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2780d2176bc1fe20
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, a partire dai tuoi messaggi e dalle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Si trovano sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, e ciascun elenco ha i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi chi stai cercando, per esempio *avvocati a Londra*: vedi [Ricerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti, il nome del negozio) viene associata alla relativa organizzazione, non a una persona, anche dopo che le hai scritto.

Una persona appare nell’elenco non appena ne viene rilevato il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome arriva. Non si usa mai il nome del servizio (LinkedIn, Slack).

## La pagina di una persona

Il link in alto ti riporta a dove hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località, oltre a una riga che riassume i vostri contatti ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti compare la data. Passaci sopra il cursore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, se è un contatto di lavoro o personale e la tua Fleet di famiglia o di lavoro, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitarla si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui è proprietaria o che ha modificato più di recente, dal più nuovo al meno recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui parli con lei. **Slack** apre il suo profilo su Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio quando un’email di lavoro è in copia al suo indirizzo personale. Oppure quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se una pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto**, poi **Segnala un bug**.

## Riepilogo

Poche righe in cima alla pagina di una persona: cosa è stato deciso, chiesto, pianificato o promesso, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Una riga vaga viene esclusa; se non c’è niente di specifico da dire, il riepilogo non compare. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il relativo conteggio e si aprono insieme.

**Modifica** il riepilogo per usare le tue parole. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarle di nuovo il riepilogo.

Le preparazioni per le riunioni lo usano, ma solo con le righe relative al lato di quell’attività (Lavoro o Personale). Rimane sulla tua Machine: il tuo team non può vederlo.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente in poi: email, riunioni e i relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e cambiamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni imminenti compaiono in cima, sotto **In arrivo**, dalla più vicina in poi; **Mostra tutti i prossimi** mostra le altre. Per ogni riunione vengono indicate le persone presenti, ciascuna una sola volta. Quelle con note o trascrizione riportano **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la cronologia aggiunge i contenuti condivisi dai compagni di team, indicando per ciascuno chi lo ha condiviso; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat vera e propria, dalla cronologia, dalla Ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. La risposta a una chat viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Una conversazione email mostra l’oggetto in grande in alto e ogni messaggio in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono ridotti a una riga: toccane uno per aprirlo. Quelli non letti restano aperti. Le conversazioni lunghe mostrano il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere il resto. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati compaiono in schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi anche trovarla sotto **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che premi si evidenzia brevemente.

In Posta in arrivo, sugli schermi larghi, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (**Mostra completate** per quelle finite), le foto, i file, i link, le persone e le organizzazioni con i rispettivi domini.

Le voci con un profilo nel Graph aprono la relativa pagina. Il pulsante Indietro riporta alla conversazione e alle eventuali informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra il proprio nome in alto (un canale Slack come #name). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca le persone che hanno scritto, dalla più recente in poi, e poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali di chi l’ha inviato.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Su uno schermo largo l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per passare da una conversazione all’altra. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Il messaggio appare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando il loro stato è noto. Le altre app non li mostrano.

Nella visualizzazione affiancata di Posta in arrivo, la conversazione email e la risposta sono centrate nel riquadro della conversazione. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e quindi non la trovi nel menu **⋮**. Se apri una conversazione in una finestra separata, **Info sulla conversazione** è comunque nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima di @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph conosce già il nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio in chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi interrotta.

Se non esiste un profilo, il nome apre un menu con il suo indirizzo o numero, se disponibile. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non compare nell’elenco attuale di Posta in arrivo. **Nuova attività** avvia un’attività con il suo nome. Premere Invio o Spazio sul nome porta al primo comando. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione appare subito con il messaggio Caricamento… e, se non è possibile raggiungerla, **Riprova**.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sull’ultimo messaggio mentre vengono caricate le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno, seleziona **Nuovi messaggi** per passare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia Indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco da cui eri partito.

Una risposta email ha l’aspetto di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo o la × per rimuoverlo. La firma e l’email citata, nascoste dietro **•••**, compaiono sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, mentre la conversazione resta sopra, con la tua foto accanto. I nomi sono su una sola riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi, Rispondi a tutti e Inoltra e include **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva ciò che hai scritto come bozza; l’icona del cestino la elimina, con **Annulla** disponibile per alcuni secondi.

Sul telefono, o dopo aver scelto **Apri in una finestra separata**, la freccia Indietro torna alla conversazione e salva ciò che hai scritto come bozza in fondo. Per eliminarla, scegli **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o Intercom, oppure in alto nella risposta email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat viene spostata mentre scrivi. I file si possono inviare con WhatsApp, Intercom ed email; le altre chat permettono di inviare solo testo. Ogni file compare sopra il campo, con una × per rimuoverlo.

WhatsApp accetta un file per messaggio e il testo che scrivi compare sotto. Un’email o una risposta Intercom accetta fino a cinque file e richiede del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a qualcun altro. Viene inviata come nuova email, non nella conversazione esistente, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la sua ×.

Premi l’icona a forma di scintilla (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Il messaggio non viene inviato finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e così via) e **Invia più tardi**; per i messaggi a cui non puoi rispondere, il menu contiene comunque **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra di una conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione è nella posta in arrivo. Apre lì lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proveniva la conversazione.

Se apri il profilo di una persona dalla conversazione, il pulsante Indietro ti riporta alla stessa conversazione e mantiene il punto in cui stavi leggendo.

Il pulsante mostra **Invio…** non appena lo premi. La conversazione resta aperta e il messaggio appare in fondo. Scegli **Annulla** accanto a **In attesa di invio** per [interromperlo](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. Una risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Quando apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta allo stato **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che la risposta è stata inviata e che sta verificando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo resta salvato per la prossima volta. Se non è stato possibile salvare una risposta dopo che hai cambiato conversazione, compare una notifica che dice che non è stata inviata. Apri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come tutti i messaggi che invii. Se un messaggio **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai compagni di team non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. In caso contrario, i tuoi familiari e amici, e le persone che sono tuoi familiari o amici (una moglie, un padre), sono considerate personali, a prescindere dall’indirizzo da cui ti scrivono. Il tuo team non può vedere i contatti personali.

## Aggiungere una persona

**Nuova persona** in cima alla sezione Persone, oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella invece di crearne una nuova. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta salvata anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al profilo.

## Modificare una persona

**Modifica**, in cima alla sua pagina, permette di cambiare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono e indirizzi email, il rapporto con te e la categoria Lavoro o Personale. Il campo **Note** serve per ricordare ciò che vuoi; le note restano anche dopo le unioni. **Salva** conserva le modifiche; **Annulla** lascia tutto com’era.

Su computer, se il nome è troppo lungo per l’intestazione di modifica, viene troncato con puntini di sospensione. Passaci sopra il cursore o controlla il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe del telefono e dell’email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra l’handle pubblico, se disponibile. Altrimenti riporta **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e non vengono perse con **Unisci** o **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic su di essa: scegli **Carica un’immagine**, selezionane una trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e regola lo zoom con il cursore, la rotellina del mouse o un gesto di pizzico, riducendolo finché la foto non rientra per intero. Le foto grandi del telefono vengono ridimensionate automaticamente e orientate nel verso giusto. **Salva** mostra subito la nuova foto ovunque. Resta salvata sulla tua Machine.

## Unire due persone

Quando è possibile che due persone siano la stessa, nella loro pagina compare una domanda e in cima alla sezione Persone viene indicato quante possibili duplicazioni ci sono. **Rivedi** le apre sotto **Stessa persona?**. **Unisci** le associa, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La tua risposta compare per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco non viene più mostrato quando non ci sono altre coppie da verificare.

Un indirizzo che somiglia solo a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposto come prova che si tratti della stessa persona. Solo tu puoi assegnare un ruolo a questa persona.

Il solo nome non basta mai per associare persone su due domini diversi, perché chiunque potrebbe scriverlo: due indirizzi su domini diversi vengono proposti solo quando c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per associare due persone con lo stesso nome ("Sam" e "Sam Lee") serve qualcosa in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome di battesimo ma i domini sono diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome di battesimo di una persona incontrata in una riunione creata da una chat, oppure l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno solo un nome in comune non vengono associati automaticamente: vengono elencati come una coppia da verificare.

**Unisci tutti** unisce contemporaneamente tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo.

Per associare due persone manualmente, apri una delle loro pagine, poi scegli **⋯**, **Stessa persona di…** e seleziona l’altra. Nella pagina della persona unita, sotto **Unita da**, trovi il motivo dell’associazione e l’opzione **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli cercati automaticamente, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. La persona non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività di compleanno di Facebook che contenga il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non consegnata

Quando un’email inviata a una persona non viene consegnata, accanto al suo indirizzo compare **Non consegnata** con la data, e gli altri suoi indirizzi vengono mostrati prima. Se è noto un altro indirizzo, le nuove bozze non vengono mai inviate a quello non funzionante. Se è l’unico, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona ti scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene consegnata.

Se un filtro nasconde una notifica di mancato recapito, l’errore viene comunque registrato. La notifica non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella di posta e uno dei due non funziona, il messaggio di risposta successivo usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non associa i due indirizzi, [un nuovo invio può indicare quale indirizzo usare](follow-ups.md).

## Ruolo e foto

Le persone con un indirizzo aziendale ricevono un ruolo, una foto, un profilo LinkedIn e la città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per le foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare questa opzione, vai in **Impostazioni**, alla sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca sul web (vedi [Pronta per le tue riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova una persona, la sua pagina mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni usano queste informazioni, ma mostrano la descrizione solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono con ciò che è già stato letto: ruolo, numero di telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli dai Contatti Google e da Salesflare; foto di un contatto da Salesflare, se Salesflare ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto WhatsApp e Telegram delle persone arrivano dalla sincronizzazione WhatsApp e dalla connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. Un’importazione dei compleanni da Facebook aggiunge la foto del profilo di una persona che non ne ha una, quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia di una foto di lavoro viene aggiunta alla scheda condivisa della persona. Le foto dei Contatti Google, WhatsApp, Telegram o Facebook, e quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai considerati un’altra persona nel Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione, la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e la relativa fonte. Per modificarli, vai in **Impostazioni**, alla sezione Account. Per inviare i tuoi recapiti a un compagno di team o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo ruolo per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle sole parole che indicano il ruolo, come un titolo. Dire di essere il tuo commercialista o cliente non basta: serve anche qualcosa da parte tua, come i tuoi messaggi o le riunioni che avete avuto. Non deve aspettare che tu confermi. Se è sbagliato, **Modifica** nella sua pagina corregge il ruolo, oppure scegli **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelle generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** la cambia direttamente.
- **Non riguarda** la persona la rende di nuovo un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione chiusa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, dove lavora una persona, il rapporto tra due persone, un’informazione o lo spostamento di un progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, il relativo **⋯** permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone, e **4 persone aggiornate oggi** in cima all’elenco indica chi sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto avvia un’attività che la riguarda. In un progetto, **Occupatene** lo trasforma in un obiettivo completo su cui la tua Machine lavorerà (vedi [Obiettivi](dashboard.md)).
