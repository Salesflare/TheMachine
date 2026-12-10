---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: 9a7c78db11d04632
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altri invii non aggiungono nessuno finché non rispondi. Li trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona. Campi, tag e importazione funzionano allo stesso modo in tutti e tre gli elenchi, che hanno filtri diversi: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il ruolo, l’organizzazione e la località, poi una riga che indica come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con diciture come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata la data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: telefoni e indirizzi email. Tocca un numero o un indirizzo per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il suo rapporto con te, se è un contatto di lavoro o personale e la tua Fleet o Fleet di famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** la apre in Slack o apre la conversazione più recente che avete avuto su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono collegati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Può succedere anche quando una persona con cui chatti prenota una chiamata tramite il link che le hai inviato e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi alcune brevi righe che riassumono le decisioni, le richieste, i piani e le promesse, indicando tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Le righe vaghe vengono escluse; se non c’è niente di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raggruppati sotto un’unica data con il numero di messaggi e si aprono insieme.

Puoi **Modifica**rlo per usare le tue parole. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito** con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** restituisce a The Machine il compito di scriverlo.

Le preparazioni per le riunioni lo usano, ma solo con le righe pertinenti a quell’attività, di lavoro o personale. Rimane sulla tua Machine e il team non lo vede.

## Cronologia

Ogni pagina di una persona o organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra anche le altre. Una riunione indica chi vi ha partecipato, una volta sola per persona. Se ha note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le regole di condivisione. In una pagina, **Team** sopra la cronologia mostra anche ciò che hanno condiviso i colleghi, con l’indicazione di chi ha condiviso ciascun elemento; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat vera e propria, dalla cronologia, dalla ricerca, dalla Posta in arrivo o da un’attività, con il campo per scrivere in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e così via.

Un’email a cui puoi rispondere si apre nella sua conversazione, con l’ultimo messaggio aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata in quella conversazione, con i campi **A** e **Oggetto** già compilati.

In una conversazione email, l’oggetto appare in grande in alto e ogni messaggio è mostrato come una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono compressi in una riga: toccane uno per aprirlo. I messaggi non letti restano aperti. In una conversazione lunga vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere Da, A, Cc e la data. Gli allegati sono mostrati come schede da aprire o scaricare.

Tocca la parte superiore di una chat o di un’email, come in WhatsApp, per aprire **Info sulla conversazione**: con chi è, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione, con **Mostra completate** per quelle concluse, le foto, i file e i link nei messaggi, le persone e tutte le organizzazioni associate dal Graph, con i relativi domini.

Ogni persona e organizzazione apre la propria pagina. Indietro torna a Info sulla conversazione, nel punto in cui l’avevi lasciata, e poi alla conversazione. In una conversazione email puoi aprire la pagina di una persona anche facendo clic sul suo nome. Le persone che il Graph non conosce ancora non hanno un link.

In una conversazione di gruppo, in un canale o in un’email inviata a più persone, in alto compare il gruppo con il suo nome, per esempio #nome per un canale Slack, non con il nome o la foto di chi ha scritto per ultimo. Un gruppo Telegram mostra la propria foto. Le sue informazioni elencano prima tutte le persone viste mentre scrivevano, dalla più recente, poi gli altri membri di WhatsApp, Telegram o Slack, in ordine alfabetico. Ogni messaggio mostra la foto del mittente o le sue iniziali.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprire la conversazione allo stesso modo. Su uno schermo largo, l’elenco rimane a sinistra e la conversazione si apre accanto; con Su e Giù puoi spostarti tra le conversazioni. Anche una conversazione a cui non puoi rispondere da qui si apre per essere letta, con una nota in fondo che spiega perché, per esempio perché è un tuo post in un canale Slack: da qui le risposte vengono inviate a una sola persona.

Se l’unico nome disponibile è quello ricavato dalla parte dell’indirizzo email prima di @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o il Graph conosce già la persona, viene mostrato quel nome.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito con Caricamento…; se non è possibile raggiungerla, compare **Riprova**.

Una chat ha l’aspetto di un’app di chat. In alto ci sono la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione riempie lo schermo, con i messaggi più recenti in fondo; scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in fondo. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Le chat rimangono sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno, seleziona **Nuovi messaggi** per andare in fondo.

Sul telefono, un messaggio si apre a tutto schermo. Tocca la freccia indietro in alto a sinistra, oppure usa il comando Indietro del telefono, per tornare all’elenco nel punto in cui l’avevi lasciato.

Una risposta email ha l’aspetto di quelle di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Seleziona **Da** quando hai più di un indirizzo. La freccia accanto a **A** mostra Ccn e l’oggetto. Tocca un nome per vedere il suo indirizzo, oppure la × per rimuoverlo. La firma e l’email citata, accessibili da **•••**, compaiono sotto il testo.

Su un computer, la risposta si apre in una scheda sotto l’ultimo messaggio, con la conversazione ancora visibile sopra e la tua foto accanto. I destinatari sono mostrati su un’unica riga: fai clic per modificare A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti o Inoltra, e contiene **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta in una finestra a tutto schermo.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva il testo come bozza; l’icona del cestino la elimina e per alcuni secondi puoi usare **Annulla**.

Sul telefono, o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva il testo come bozza in fondo. Per eliminarla, seleziona **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo di WhatsApp o in cima a una risposta email. Sul telefono, il pulsante della fotocamera accanto scatta una foto; in una chat si sposta mentre scrivi. Puoi inviare file su WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file compare sopra il campo con una × per rimuoverlo. WhatsApp accetta un file per messaggio, e il testo che scrivi viene aggiunto sotto. Le email accettano fino a cinque file.

Premi **Inoltra** sotto la conversazione email per inviarla a un’altra persona. Viene inviata come nuova email, non nella stessa conversazione, con l’email e i suoi allegati sotto il tuo testo. Rimuovi un allegato con la relativa ×.

Premi l’icona della scintilla (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** per aprire l’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche per un messaggio a cui non puoi rispondere trovi **Info sulla conversazione** e **Apri in**.

Dopo aver premuto il pulsante di invio, la conversazione resta aperta e il messaggio compare subito in fondo con la dicitura "Invio in corso…" finché non viene inviato. Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per inviarlo di nuovo. Il messaggio rimane nella conversazione anche se la riapri prima che l’app stessa lo sincronizzi.

Se chiudi la finestra senza inviare, il testo viene salvato per la prossima volta. Compare in Attività come qualsiasi altro messaggio che invii. Se non è possibile programmare **Invia più tardi** o impostare un inoltro, il messaggio rimane in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo dove The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non prevedono questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro tipo, indicato nella pagina. Se hai scelto tu (**Modifica**), la tua scelta prevale. Altrimenti, la tua famiglia e i tuoi amici, e chi è una persona di famiglia o un amico per te (moglie, padre), sono contatti personali, indipendentemente dall’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li hai, un indirizzo email e un’organizzazione. Se nel Graph c’è già una persona simile, il modulo te la mostra per prima, così puoi aprire quella invece di aggiungerne una nuova. **Aggiungi** apre la nuova pagina.

La persona che aggiungi rimane anche se non ci sono ancora messaggi. Il suo primo messaggio verrà associato alla sua pagina.

## Modificare una persona

**Modifica**, in cima alla pagina, permette di cambiare nome, ruolo, organizzazione, località, LinkedIn, numeri di telefono e indirizzi email, il suo rapporto con te e se è un contatto di lavoro o personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo le fusioni. **Salva** applica le modifiche, **Annulla** le annulla.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello ricavato dai messaggi.

Per cambiare la foto, fai clic su quella attuale: seleziona **Carica un’immagine**, scegli una foto trovata per quella persona oppure **Rimuovi foto**. Prima di salvarla, ritagliala: trascina la foto per spostarla nel cerchio e usa il cursore, la rotellina del mouse o il pizzico per ingrandire o ridurre finché l’immagine non rientra tutta. Le foto grandi scattate con il telefono vengono ridotte e orientate correttamente. **Salva** aggiorna subito la foto ovunque. Rimane sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, nella loro pagina compare la domanda e in cima alla sezione Persone viene indicato il numero di possibili duplicati. **Rivedi** mostra le persone sotto **Stessa persona?**. **Unisci** le collega, insieme a tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate definitivamente. La risposta compare per un momento sulla coppia, che poi scompare dall’elenco. Quando non rimangono domande, l’elenco scompare.

Una persona con un indirizzo che somiglia solo a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona; solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare persone di due domini diversi, perché chiunque può scriverlo: due indirizzi di domini diversi vengono proposti come appartenenti alla stessa persona solo se c’è un altro collegamento, come le stesse persone o un progetto di piccole dimensioni. Per un nome proprio senza cognome ("Sam" e "Sam Lee") serve un ulteriore elemento, come la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo stesso nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte come la stessa solo se hanno lo stesso numero di telefono o profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata in una riunione organizzata da una chat, oppure se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona nella chat dice che è suo, ti viene chiesto di confermare. The Machine non apre link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo un nome non vengono associati automaticamente: vengono mostrati come una domanda.

**Unisci tutti** unisce subito tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. Se selezioni **Annulla** subito dopo, le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. La pagina della persona unita indica il motivo sotto **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei vengono rimosse: la sua scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano rimangono, ma senza il suo nome. Non verrà aggiunta di nuovo, nemmeno con un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. L’operazione non può essere annullata.

## Email non recapitate

Quando un’email inviata a una persona non viene recapitata, il suo indirizzo mostra **Non recapitata** con la data, e un altro suo indirizzo viene usato per primo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio mostra un avviso, ma puoi comunque inviare l’email.

Un mancato recapito viene registrato quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata lì viene recapitata.

## Ruolo e foto

Per le persone con un indirizzo aziendale, vengono cercati il ruolo, la foto, il profilo LinkedIn e la città, come per i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca riceve solo il loro nome e il dominio aziendale. Per la foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

Questa opzione disattiva anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

L’opzione disattiva anche la consultazione del sito web prima di una prima riunione e la ricerca sul web (vedi [Pronti per le tue riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, nella sua pagina compaiono anche la descrizione, da quanto tempo ricopre il ruolo attuale e i due ruoli precedenti. Anche le preparazioni possono usare queste informazioni; la descrizione viene usata solo se la persona non ha una biografia propria.

Le informazioni sui tuoi contatti si arricchiscono anche con quelle già disponibili: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto da Salesflare se il servizio ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti nel Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Tutto rimane sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene aggiunta alla scheda condivisa della persona. Le foto di Contatti Google, WhatsApp, Telegram o Facebook e quelle che hai modificato o rimosso non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, appartengono sempre a te e mai a una persona del Graph. Se cerchi te o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**; un’importazione salta la riga che ti riguarda.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare i tuoi dati di contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il suo rapporto con te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che dica di essere il tuo commercialista o cliente: servono anche elementi da parte tua, come i tuoi messaggi o le riunioni che avete avuto. Non serve aspettare che tu lo confermi. Se è sbagliato, **Modifica** nella sua pagina corregge il dato, oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La tua assistente impara dalle tue modifiche.

## Cosa sa di una persona

I dati che la riguardano si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento conserva quelli generali. **Aggiungi** permette di aggiungere un’informazione con parole tue. Ogni informazione ha un menu:

- **Modifica** permette di modificarla direttamente.
- **Non riguarda** quella persona la trasforma di nuovo in un’informazione generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione espansa appena sopra la cronologia di una persona, organizzazione o progetto, elenca ciò che la tua Machine ha modificato o appreso: un ruolo, dove lavora una persona, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga indica la data e la fonte; tocca la fonte per leggere il messaggio.

Se un’informazione è sbagliata, usa **⋯** sulla relativa riga per correggerla: **Modifica**, **Rimuovi**, **Non riguarda** quella persona o **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le restanti.

Una persona aggiornata oggi dalla tua Machine è contrassegnata da un puntino nell’elenco Persone, e in cima all’elenco compare **4 persone aggiornate oggi** con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, organizzazione o progetto crea un’attività che la riguarda.
