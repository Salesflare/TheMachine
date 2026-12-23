---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: machine/graph/core.py, crm.py, bounces.py, enrichment.py, machine/people/record_log.py, dashboard.html
order: 2
translated: 2e92da05bf24038f
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Cerca un nome o descrivi la persona che cerchi, ad esempio *avvocati a Londra*: vedi [Cerca](graph.md#search).

Una casella condivisa (info@, assistenza clienti o il nome di un negozio) è associata alla sua organizzazione, non a una persona, anche dopo che le scrivi.

Una persona compare nell’elenco quando ne viene rilevato il nome. Una chat il cui mittente non ha ancora un nome resta in Posta in arrivo e viene aggiunta a Persone quando il nome è disponibile. Non si usa mai il nome del servizio (LinkedIn, Slack).

## La pagina di una persona

Il link in alto ti riporta al punto da cui hai aperto la pagina: **Posta in arrivo**, **Attività** o Calendario, oppure **Persone** se l’hai aperta dall’elenco Persone. Funziona allo stesso modo su computer e telefono.

All’inizio trovi la foto, il nome, il titolo, l’organizzazione e la località, più una riga che riassume i contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con formule come "adesso", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata la data. Passaci sopra il cursore per vedere la data esatta. Più sotto trovi:

- **Contatto**: i numeri di telefono e gli indirizzi email. Tocca un elemento per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il tipo di contatto, Lavoro o Personale, e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, **Invita su The Machine** ti permette di preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Documenti**: i file Google Docs e Word di cui sono proprietari o che hanno modificato per ultimi, dal più recente. Vedi [Documenti](docs.md#on-people-and-projects).
- **Anche su**: gli altri luoghi in cui chatti con loro. **Slack** apre il loro profilo su Slack o la chat più recente che avete su Slack.
- Le persone e i progetti di cui fanno parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la loro **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio quando un’email di lavoro contiene in CC il suo indirizzo personale. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, apri **Aiuto** e poi **Segnala un bug**.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe su decisioni, richieste, piani e promesse, con i nomi di tutte le persone coinvolte. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno, oppure nel giro di qualche ora quando cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse. Se non c’è nulla di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data, con il numero di messaggi, e si aprono insieme.

**Modifica** il riepilogo per riscriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per ripristinare la versione di The Machine.

La preparazione delle riunioni usa il riepilogo, ma solo le righe relative al tipo di attività, Lavoro o Personale. Resta sulla tua Machine: il team non può vederlo.

## Cronologia

Ogni pagina di persona e organizzazione ha una cronologia, dalla più recente alla più vecchia: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future sono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** visualizza le altre. Per ogni riunione vengono indicate le persone presenti, ciascuna una sola volta. Quelle con note o trascrizione mostrano **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono tue: il Graph del team mostra solo ciò che consentono le tue impostazioni di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge ciò che hanno condiviso i tuoi colleghi, indicando chi ha condiviso ogni elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Seleziona un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca, da Posta in arrivo o da un’attività, con il campo di testo in basso. Le risposte alle chat vengono inviate nella stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto è ben visibile in alto e ogni messaggio appare come una scheda, con il più recente in cima allo schermo. I messaggi meno recenti si riducono a una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; seleziona **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per visualizzare Da, A, Cc e la data. Gli allegati appaiono come schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovarle anche sotto **Altre opzioni** (⋮). Sugli schermi touch, solo il controllo che premi viene evidenziato per qualche istante.

In Posta in arrivo, sugli schermi larghi, le informazioni sulla conversazione si aprono accanto alla conversazione. Sul telefono si aprono in una schermata a parte. Scorri in basso per vedere le sezioni successive.

Le informazioni sulla conversazione mostrano con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Più sotto trovi le attività della conversazione (seleziona **Mostra completate** per vedere quelle concluse), foto, file, link, persone e organizzazioni con i relativi domini.

Le voci collegate a un profilo nel Graph aprono la pagina corrispondente. Indietro ti riporta alla conversazione e alle informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome, per esempio #nome per un canale Slack. I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Le informazioni sulla conversazione elencano prima le persone che hanno scritto, dalla più recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Ogni messaggio mostra la foto o le iniziali del mittente.

In Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla allo stesso modo. Sugli schermi larghi l’elenco resta a sinistra e la conversazione si apre accanto. Usa Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo trovi il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure seleziona **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nel thread con **×** per tornare al canale. Il messaggio appare in fondo dopo aver premuto **Invia**.

I messaggi WhatsApp mostrano [segni di spunta accanto all’ora](whatsapp.md#what-it-reads) quando lo stato è disponibile. Le altre app non mostrano questi segni.

Nella vista affiancata di Posta in arrivo, la conversazione email e la risposta sono al centro del pannello. Quando c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra, quindi non la troverai nel menu **⋮**. Se apri una conversazione in una finestra separata, trovi comunque **Info sulla conversazione** nel menu.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima della @, Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già presente un nome noto, viene mostrato quel nome.

Seleziona il nome o la foto di chi ha inviato un messaggio in chat, un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove eri rimasto.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibile. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non è nell’elenco attuale di Posta in arrivo. **Nuova attività** avvia un’attività con il nome della persona. Premi Invio o Spazio sul nome per selezionare la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con il messaggio Caricamento… e l’opzione **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre vengono caricate le foto. Se stai leggendo messaggi precedenti quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre in una schermata a parte. Tocca la freccia indietro in alto a sinistra o usa il comando Indietro del telefono per tornare all’elenco da cui eri partito.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da una modalità all’altra. Seleziona **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo oppure **×** per rimuoverlo. La firma e l’email citata, dietro **•••**, vengono aggiunte sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I destinatari sono su un’unica riga: selezionala per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra e contiene **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino lo elimina, con l’opzione **Annulla** disponibile per qualche secondo.

Sul telefono o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, seleziona **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o Intercom oppure in cima alla risposta a un’email. Sul telefono, la fotocamera accanto scatta una foto; in una chat, si sposta mentre scrivi. Puoi inviare file con WhatsApp, Intercom ed email; le altre chat consentono solo messaggi di testo. Ogni file appare sopra il campo, con una **×** per rimuoverlo.

WhatsApp consente un file per messaggio e il testo che scrivi viene aggiunto sotto. Un’email o una risposta Intercom può contenere fino a cinque file e deve includere del testo.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione originale, con l’email e i relativi allegati sotto il testo. Rimuovi un allegato con la relativa **×**.

Premi l’icona a forma di scintilla (**Crea una bozza per me**) per creare una bozza modificabile. Non viene inviata finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Anche i messaggi a cui non puoi rispondere hanno le opzioni **Info sulla conversazione** e **Apri in**.

In Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori da Posta in arrivo, il menu **⋮** offre anche **Apri in Posta in arrivo** se la conversazione è lì. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui proviene la conversazione.

Se apri il profilo di una persona dalla conversazione, Indietro ti riporta alla stessa conversazione, mantenendo il punto in cui eri arrivato nella lettura.

Il pulsante mostra **Invio…** appena lo premi. La conversazione resta aperta e il messaggio compare in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. La risposta inviata resta nella conversazione anche prima che l’app la sincronizzi.

Se apri la conversazione da un’[attività](cards.md), la risposta inviata viene conteggiata per quell’attività. Un sollecito la riporta a **In attesa di altri**. Quando la tua Machine deve leggere l’effetto della risposta, l’attività indica che è stata inviata e che sta verificando cosa resta da fare.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Se non è stato possibile salvare una risposta dopo che hai cambiato conversazione, compare un avviso. Apri la conversazione originale per ritrovare la bozza.

Una risposta inviata compare in Attività come qualsiasi messaggio che invii. Se una risposta con **Invia più tardi** o un inoltro è stato salvato ma non è stato possibile metterlo in coda, resta in un’attività e puoi inviarlo da lì.

**Rispondi** compare solo dove The Machine può inviare la risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al tipo indicato nella loro pagina. Se hai scelto tu (**Modifica**), la tua scelta ha la precedenza. Altrimenti, i membri della tua famiglia e i tuoi amici, così come le persone che sono tuoi familiari o amici (una moglie, un padre), sono Personali, qualunque sia l’indirizzo da cui scrivono. Il team non vede i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima a Persone oppure **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel Graph è già presente una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al profilo.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, titolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il tipo di rapporto e la categoria Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo le unioni. **Salva** applica le modifiche, **Annulla** lascia tutto com’era.

Su computer, se un nome lungo non entra nell’intestazione di modifica, viene troncato con i puntini di sospensione. Passaci sopra il cursore o guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe di telefono e email lasciano spazio al pulsante di rimozione.

In **Contatto**, il link LinkedIn mostra il nome utente pubblico, se disponibile. Altrimenti mostra **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dati vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello dei messaggi.

Per cambiare la foto, selezionala: **Carica un’immagine**, scegli una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascinala per spostarla nel cerchio e ingrandiscila o rimpiccioliscila con il cursore, la rotellina del mouse o un gesto di pizzicamento, finché l’intera foto non rientra. Le foto grandi scattate con il telefono vengono ridimensionate e orientate correttamente. **Salva** aggiorna subito la foto ovunque. Resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, nella loro pagina compare la domanda e in cima a Persone viene indicato il numero di possibili duplicati. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le accorpa con tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate in modo definitivo. La tua scelta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da verificare.

Una persona con un indirizzo che somiglia appena a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per collegare due persone di domini diversi, perché chiunque può usare lo stesso nome. Due indirizzi su domini diversi vengono proposti solo se c’è un altro collegamento, come le stesse persone o un progetto piccolo. Per un solo nome proprio ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome ma un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome proprio ma i domini sono diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio a una riunione creata da una chat, o se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che le appartiene, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo un nome in comune non vengono associati automaticamente: vengono mostrati come coppia da verificare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta, tranne quelle che hai contrassegnato con **Non è la stessa**. Se selezioni subito **Annulla**, le separi di nuovo tutte.

Per unire due persone manualmente, aprine una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. La pagina della persona unita indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: il profilo, gli indirizzi, i dati trovati, i messaggi solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma senza il suo nome. Non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività di compleanno di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email respinte

Quando un’email inviata a una persona viene respinta, accanto al suo indirizzo compare **Respinto** con la data, mentre un suo altro indirizzo viene messo al primo posto. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta dice che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene cancellato quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì arriva a destinazione.

Se un filtro nasconde una notifica di mancata consegna, l’indirizzo viene comunque segnato come respinto. La notifica non compare in Posta in arrivo e non crea un’attività né invia una notifica.

Se hai scritto alla stessa persona da due indirizzi usando la stessa casella e uno dei due viene respinto, un messaggio di risposta usa l’indirizzo funzionante e la relativa conversazione email.
Anche se Persone non collega i due indirizzi, [un nuovo invio può indicarti quale usare](follow-ups.md).

## Titolo professionale e foto

Alle persone con un indirizzo aziendale vengono associati titolo professionale, foto, LinkedIn e città, cercati come i [dati delle organizzazioni](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve l’hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questo disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova una persona, la sua pagina mostra anche la descrizione personale, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione delle riunioni usa queste informazioni; la descrizione personale viene usata solo se la persona non ha una propria biografia.

I tuoi contatti si arricchiscono anche con le informazioni già disponibili: titolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; titoli professionali da Contatti Google e Salesflare; e la foto di un contatto da Salesflare, se Salesflare ne conserva una. Passa il cursore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei profili WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione WhatsApp e il collegamento alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. I gruppi WhatsApp condividono il limite giornaliero. Quando salvi un’importazione di compleanni di Facebook, viene aggiunta la foto del profilo delle persone che non ne hanno una ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto di lavoro viene condivisa insieme al profilo della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Informazioni su di te

I tuoi indirizzi e numeri, compresi gli alias, sono sempre tuoi e non vengono mai considerati persone nel Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; durante un’importazione la tua riga viene ignorata.

La sezione Informazioni su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividere un contatto](share-contact.md).

## Il loro rapporto con te

I ruoli rilevati dalla tua Machine nei messaggi compaiono nella loro pagina sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che una persona dica di essere il tuo commercialista o un tuo cliente: servono anche elementi dalla tua parte, come i tuoi messaggi o le riunioni con lei. Non viene attesa una tua conferma. Se il ruolo non è corretto, correggilo con **Modifica** nella pagina oppure con **⋯** sulla riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Cosa sa di una persona

I dati sulle persone si trovano nella loro pagina, sotto **Informazioni note**; Apprendimento raccoglie quelli generali. Seleziona **Aggiungi** per aggiungerne un altro con parole tue. Ogni dato ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** la persona per trasformarlo di nuovo in un dato generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, che puoi espandere sopra la cronologia di una persona, organizzazione o progetto, elenca le modifiche e le informazioni apprese dalla tua Machine: un ruolo, il luogo di lavoro, il rapporto tra due persone, un dato o uno spostamento di progetto. Ogni riga indica la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** permette di correggerla subito: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone; in cima all’elenco compare **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda. In un progetto, **Occupatene** lo affida interamente alla tua Machine come obiettivo su cui lavorare (vedi [Obiettivi](dashboard.md)).
