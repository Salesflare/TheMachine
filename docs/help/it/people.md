---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: ad77082c9f6afed6
---
Tutte le persone con cui sei in contatto, dalle più vicine in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre comunicazioni non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** aggiunge una persona all’elenco. I campi, i tag e l’importazione funzionano allo stesso modo in tutti e tre gli elenchi, ma ognuno ha i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Usa **‹ Posta in arrivo** per tornare alla conversazione da cui hai aperto la pagina. Altrimenti, **‹ Persone** ti riporta all’elenco delle persone. Il link è lo stesso su computer e telefono.

In alto trovi la foto, il nome, il ruolo, l’organizzazione e la località della persona, oltre a una riga che riassume i vostri contatti ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto più recente è indicato con diciture come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per quelli meno recenti viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un recapito per chiamare o scrivere, oppure **Copia** per copiarlo. Qui trovi anche il **Compleanno** e la sua fonte (Contatti Google, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: il ruolo che ha per te, il tipo di contatto, Lavoro o Personale, e la tua famiglia o Fleet, con **Vedi in Fleet**.
- **Network** (sotto **Con te**): se non viene trovata una Machine, con **Invita su The Machine** puoi preparare un invito. Sul telefono, il pulsante per invitare si trova sotto lo stato.
- **Anche su**: gli altri servizi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la conversazione Slack più recente con lei.
- Le **Persone** e i **Progetti** di cui fa parte, gli elementi **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che appartengono alla stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il cognome corrispondono.

Se la pagina mostra **Impossibile caricare la pagina.**, tocca **Riprova**. Se il messaggio continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi poche righe che riassumono cosa è stato deciso, chiesto, programmato o promesso, indicando tutte le persone coinvolte. The Machine lo aggiorna quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore se cambia qualcosa che riguarda quella persona, per esempio una nuova scadenza o una richiesta ritirata.

Le righe vaghe non vengono incluse. Se non c’è nulla di specifico da dire, il riepilogo non viene mostrato. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno condividono una data con il numero di messaggi e si aprono insieme.

Usa **Modifica** per scriverlo a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** ripristina il riepilogo generato da The Machine.

La preparazione alle riunioni usa il riepilogo, ma solo le righe pertinenti all’attività, Lavoro o Personale. Il riepilogo resta sulla tua Machine e non è visibile al team.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi Zoom, conversazioni Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione vengono indicate le persone presenti, una sola volta ciascuna. Se sono disponibili note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le regole di condivisione. In una pagina, **Team** sopra la cronologia mostra anche i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre direttamente dalla cronologia, dalla Ricerca, da Posta in arrivo o da un’attività. Il campo per scrivere si trova in fondo. La risposta viene inviata alla stessa chat su LinkedIn, WhatsApp, Slack e servizi simili.

Un’email a cui puoi rispondere si apre nella sua conversazione, con il messaggio più recente aperto e le opzioni **Rispondi**, **Rispondi a tutti** e **Inoltra** sotto. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

L’oggetto della conversazione email viene mostrato in grande in alto. Ogni messaggio appare in una scheda, con il più recente in cima allo schermo. I messaggi meno recenti sono raccolti in una riga: toccala per aprirli. I messaggi non letti restano aperti. Nelle conversazioni lunghe vengono mostrati il primo e l’ultimo messaggio; fai clic su **altri messaggi** per vedere gli altri. Tocca **a …** sotto il mittente per vedere i campi Da, A, Cc e la data. Gli allegati appaiono in schede da aprire o scaricare.

Tocca il nome, la foto o uno spazio vuoto nell’intestazione di una chat o di un’email per aprire **Info sulla conversazione**. Puoi trovare questa opzione anche in **Altre opzioni** (⋮). Sui touchscreen, solo il controllo che tocchi viene evidenziato brevemente.

Nella Posta in arrivo, su uno schermo ampio, Info sulla conversazione si apre accanto alla conversazione. Sul telefono si apre in una schermata separata. Scorri verso il basso per vedere le sezioni successive.

Info sulla conversazione mostra con chi stai parlando, il suo numero o indirizzo e il canale, oltre a **Profilo** e **Nuova attività**. Sotto trovi le attività della conversazione (usa **Mostra completate** per quelle concluse), le foto, i file, i link, le persone e le organizzazioni con i relativi domini.

Le voci con un profilo nel Graph aprono la rispettiva pagina. Torna indietro per riprendere la conversazione e visualizzare le informazioni che avevi aperto.

Un gruppo, un canale o un’email inviata a più persone mostra in alto il proprio nome (un canale Slack appare come #nome). I gruppi WhatsApp e Telegram mostrano la propria foto, se disponibile. Info sulla conversazione elenca prima le persone che hanno scritto, dalla più recente alla meno recente, poi gli altri membri indicati dal servizio, in ordine alfabetico. Accanto a ogni messaggio compare la foto o l’iniziale del mittente.

Nella Posta in arrivo, fai clic o tocca una riga, oppure premi Invio dopo averla selezionata, per aprire la conversazione allo stesso modo. Su uno schermo ampio, l’elenco resta a sinistra e la conversazione si apre accanto. Usa le frecce Su e Giù per spostarti tra le conversazioni. Se non puoi rispondere, in fondo compare il motivo.

In un [canale Slack o messaggio diretto di gruppo](slack.md#what-it-can-send), scrivi nel campo per inviare un messaggio alla conversazione oppure scegli **Rispondi nella conversazione** su un messaggio. Chiudi la risposta nella conversazione con **×** per tornare al canale. Dopo aver premuto **Invia**, il tuo messaggio compare in fondo.

Quando lo stato è noto, accanto all’ora dei tuoi messaggi WhatsApp compaiono [dei segni di spunta](whatsapp.md#what-it-reads). Le altre app non li mostrano.

Nella Posta in arrivo affiancata, la conversazione email e la risposta sono al centro del pannello. Se c’è spazio per tre colonne, **Info sulla conversazione** resta visibile a destra e non compare nel menu **⋮**. Se apri una conversazione in una finestra separata, trovi comunque **Info sulla conversazione** nel menu.

Se il solo nome disponibile è quello ricavato dalla parte dell’indirizzo email che precede @, la Posta in arrivo, l’intestazione della conversazione e **Info sulla conversazione** mostrano l’indirizzo completo. Se la fonte fornisce un nome visualizzato o nel Graph è già noto un nome, viene mostrato quello.

Fai clic sul nome o sulla foto del mittente sopra un messaggio di chat, su un nome nell’intestazione di un’email o in **Info sulla conversazione**, oppure su una menzione @ riconosciuta da The Machine. Se esiste un profilo, si apre nel Graph. Torna indietro per riprendere la lettura da dove l’avevi interrotta.

Se non esiste un profilo, il nome apre un menu con l’indirizzo o il numero, se disponibili. **Messaggio** apre una conversazione individuale esistente dallo stesso account, anche se non compare nell’elenco attuale della Posta in arrivo. **Nuova attività** crea un’attività con il nome della persona. Premi Invio o Spazio sul nome per selezionare la prima azione. Premi Esc per chiudere il menu.

Se la tua Machine è lenta o si sta riavviando, il nome della conversazione compare subito insieme a Caricamento… e all’opzione **Riprova** se non è possibile raggiungerla.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona accanto all’icona dell’app, il suo nome e il nome dell’app sotto. La conversazione occupa lo schermo, con i messaggi più recenti in fondo. Scorri verso l’alto per vedere quelli meno recenti. Scrivi nel campo in basso. Premi Invio o il pulsante circolare di invio per mandare il messaggio, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio aggiunge una nuova riga e la tastiera si apre solo quando tocchi il campo.

Le chat restano sul messaggio più recente mentre si caricano le foto. Se stai leggendo messaggi meno recenti quando ne arriva uno nuovo, seleziona **Nuovi messaggi** per tornare in fondo.

Sul telefono, un messaggio si apre in una schermata separata. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco nel punto in cui l’avevi lasciato.

La risposta a un’email ha l’aspetto di quella di Gmail. Premi **Rispondi**, **Rispondi a tutti** o **Inoltra** per scrivere, con il cursore già nel campo di testo. L’icona prima dei nomi permette di passare da un’opzione all’altra. Scegli **Da** se hai più di un indirizzo. La freccia accanto a **A** mostra i campi Ccn e oggetto. Tocca un nome per vedere il suo indirizzo, oppure tocca la × accanto al nome per rimuoverlo. La firma e l’email citata, dietro **•••**, vengono aggiunte sotto il testo.

Su computer, la risposta si apre in una scheda sotto l’ultimo messaggio, mentre la conversazione resta sopra, con la tua foto accanto. I nomi sono mostrati su una riga: fai clic per modificare i campi A, Cc e Ccn.

Il menu all’inizio permette di passare da Rispondi a Rispondi a tutti e Inoltra. Include anche **Modifica l’oggetto** e **Apri in una finestra separata**, che apre la risposta a schermo intero.

Premi Ctrl+Invio o ⌘Invio per inviare. Esc chiude la scheda e salva quello che hai scritto come bozza; l’icona del cestino la elimina, con l’opzione **Annulla** disponibile per qualche secondo.

Sul telefono o dopo aver selezionato **Apri in una finestra separata**, la freccia indietro torna alla conversazione e salva quello che hai scritto come bozza in fondo. Per eliminarla, seleziona **Scarta bozza** sotto ⋮.

Per inviare un file, premi la graffetta: nel campo WhatsApp o in alto nella risposta a un’email. Sul telefono, la fotocamera accanto alla graffetta scatta una foto; in una chat si sposta mentre scrivi. I file si possono inviare su WhatsApp e via email; nelle altre chat puoi inviare solo testo. Ogni file appare sopra il campo con una × per rimuoverlo. Su WhatsApp puoi inviare un file per messaggio e il testo che scrivi viene aggiunto sotto. In un’email puoi allegare fino a cinque file.

Premi **Inoltra** sotto una conversazione email per inviarla a un’altra persona. Verrà inviata come nuova email, non nella conversazione, con il messaggio e i relativi allegati sotto il testo. Rimuovi un allegato con la × accanto.

Premi l’icona a forma di stellina (**Crea una bozza per me**) per creare una bozza che puoi modificare. Non viene inviata finché non premi Invia. Il menu **⋮** in alto a destra contiene **Info sulla conversazione**, **Apri in** l’app (WhatsApp, Gmail e simili) e **Invia più tardi**. Per i messaggi a cui non puoi rispondere, il menu contiene comunque **Info sulla conversazione** e **Apri in**.

Nella Posta in arrivo e nella finestra della conversazione, **Info sulla conversazione** è indicato da una i cerchiata. Fuori dalla Posta in arrivo, il menu **⋮** include anche **Apri in Posta in arrivo** se la conversazione è presente. Si apre lo stesso messaggio. Il pulsante Indietro del browser ti riporta alla pagina da cui provieni.

Dopo aver premuto Invia, la conversazione resta aperta e il tuo messaggio compare subito in fondo. Seleziona **Annulla** accanto a **In attesa di invio** per [interrompere l’invio](inbox.md#open-and-reply). Se l’invio non riesce, compare **Non inviato**: premi **Riprova** per tentare di nuovo. Quando riapri la conversazione, la risposta inviata resta visibile anche se l’app non l’ha ancora sincronizzata.

Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. In Attività compare come qualsiasi altro messaggio inviato. Se non è possibile programmare **Invia più tardi** o inoltrare un messaggio, viene creata un’attività da cui potrai inviarlo.

**Rispondi** compare solo quando The Machine può inviare una risposta. Le riunioni, le notifiche e i messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** mostrano le persone in base al tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, le persone della tua famiglia e i tuoi amici, così come i familiari o gli amici per te (una moglie, un padre), sono classificati come Personale, qualunque sia l’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Seleziona **Nuova persona** in cima alla sezione Persone oppure **+** nella barra in alto sul telefono. Inserisci il nome e, se li conosci, l’indirizzo email e l’organizzazione. Se nel Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprirla invece di crearne una nuova. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il suo primo messaggio viene associato al suo profilo.

## Modificare una persona

Seleziona **Modifica** in cima alla pagina per modificare nome, ruolo, organizzazione, località, profilo LinkedIn, numeri di telefono, indirizzi email, ruolo per te e tipo di contatto, Lavoro o Personale. Il campo **Note** serve per ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Su computer, se il nome è troppo lungo per l’intestazione di modifica, alla fine compare un’ellissi. Passaci sopra con il puntatore o guarda il campo **Nome** per leggerlo per intero.

I campi di modifica occupano tutta la larghezza del contenuto della pagina. Le righe per numeri di telefono e indirizzi email lasciano spazio al pulsante per rimuoverli.

In **Contatto**, se disponibile, il link LinkedIn mostra il nome utente pubblico della persona. Altrimenti compare **Profilo LinkedIn**. Entrambi aprono il profilo salvato.

Le modifiche restano anche quando i dettagli vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato automaticamente. Se svuoti il nome, viene ripristinato quello ricavato dai suoi messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per la persona oppure **Rimuovi foto**. Prima di salvarla, ritaglia l’immagine: trascinala per spostarla nel cerchio e usa il cursore, la rotellina del mouse o un gesto di avvicinamento per ridurla finché non entra tutta nel riquadro. Le foto grandi del telefono vengono ridotte automaticamente e ruotate nel verso giusto. **Salva** aggiorna subito la foto ovunque. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa persona, la loro pagina ti chiede se sono la stessa. In cima alla sezione Persone viene indicato il numero di possibili doppioni. **Rivedi** li mostra sotto **Stessa persona?**. **Unisci** li combina, mantenendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** li mantiene separati. La risposta compare per qualche istante sulla coppia, poi la coppia scompare dall’elenco. L’elenco scompare quando non ci sono più casi da verificare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, come acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non è mai sufficiente per unire due persone di domini diversi, perché chiunque può scrivere un nome. Due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto condiviso con pochi partecipanti. Per un nome di battesimo da solo ("Sam" e "Sam Lee") serve un’ulteriore corrispondenza: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi gli altri tuoi indirizzi in **Impostazioni**, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se corrisponde solo il nome di battesimo tra domini diversi, come "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome di battesimo di una persona incontrata in una riunione organizzata da una chat, oppure se l’indirizzo appartiene a una persona che conoscevi già ma solo la persona nella chat dice che è suo, ti viene chiesto di confermare. The Machine non apre mai un link per verificarlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale con il solo nome in comune non vengono associati automaticamente: vengono mostrati come caso da verificare.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle contrassegnate con **Non è la stessa**. Subito dopo, **Annulla** le separa di nuovo tutte.

Per unire due persone manualmente, aprine una, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra. Nella pagina della persona unita trovi i dettagli in **Unita da**, con **Annulla** per separarle di nuovo.

## Eliminare una persona definitivamente

Nella pagina della persona, apri il menu ⋯, seleziona **Elimina definitivamente…** e poi **Elimina**. La persona e tutte le informazioni che la tua Machine conosce su di lei verranno rimosse: il profilo, gli indirizzi, i dettagli cercati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività sui compleanni di Facebook con il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinte

Quando un’email inviata a una persona viene respinta, accanto all’indirizzo compare **Respinto** con la data e, se disponibile, viene mostrato prima un altro suo indirizzo. Se è noto un altro indirizzo, le nuove bozze non verranno mai inviate a quello respinto. Se è l’unico indirizzo, il foglio di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email risulta respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. Lo stato viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene consegnata.

## Ruolo e foto

Per le persone con un indirizzo aziendale vengono cercati ruolo, foto, profilo LinkedIn e città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il nome della persona e il dominio aziendale. Per cercare una foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare questa funzione in **Impostazioni**, nella sezione Sicurezza, con **Cerca i contatti di lavoro**.

Così facendo si disattiva anche la [ricerca sul web prima della prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione disattiva anche la consultazione dei siti web prima della prima riunione e la ricerca sul web (vedi [Preparazione alle riunioni](calendar.md#ready-for-your-meetings)).

Se la ricerca trova informazioni sulla persona, la sua pagina mostra anche la descrizione personale, da quando ricopre il ruolo attuale e i due ruoli precedenti. Le preparazioni alle riunioni usano anche queste informazioni, ma la descrizione personale viene inclusa solo se la persona non ne ha una propria.

I tuoi contatti si arricchiscono anche delle informazioni che i servizi hanno già trovato: ruolo, telefono e fuso orario da Slack; biografia e località da X; titolo professionale e foto da LinkedIn; ruoli da Contatti Google e Salesflare; foto del contatto da Salesflare, se il servizio la conserva. Passa il puntatore sulla riga sotto il nome per vedere la fonte.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai ruoli e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto dei contatti WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat Telegram: fino a 50 ricerche al giorno per ciascun servizio, solo per le persone già presenti nel Graph. I gruppi WhatsApp condividono il limite giornaliero. L’importazione dei compleanni di Facebook aggiunge la foto del profilo delle persone senza foto quando la salvi ([Routine](routines.md)). Le foto restano sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una copia ridotta della foto professionale viene inclusa nella scheda condivisa della persona. Non vengono mai condivise le foto da Contatti Google, WhatsApp, Telegram o Facebook, né quelle che hai modificato o rimosso.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, sono sempre tuoi e non vengono mai associati a una persona nel Graph. Se cerchi te stesso o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Le importazioni ignorano la tua riga.

La sezione Su di te elenca i tuoi indirizzi e la relativa fonte. Puoi modificarli in **Impostazioni**, nella sezione Account. Per inviare il tuo contatto a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Il ruolo che ha per te

I ruoli che la tua Machine rileva nei messaggi compaiono nella pagina della persona, sotto **Per te**, insieme alle sole parole che indicano il ruolo, per esempio un titolo. Se qualcuno dice di essere il tuo commercialista o un tuo cliente non basta: serve anche un riscontro da parte tua, come i tuoi messaggi o le riunioni con quella persona. Non devi confermare nulla. Se il ruolo è sbagliato, **Modifica** nella sua pagina lo corregge, oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La tua Machine impara dalle modifiche.

## Informazioni che conosce su una persona

I fatti che riguardano una persona si trovano nella sua pagina, sotto **Informazioni note**; Apprendimento raccoglie quelli generali. Usa **Aggiungi** per aggiungerne uno con parole tue. Ogni fatto ha un menu:

- **Modifica** lo cambia direttamente.
- **Non riguarda** la persona lo trasforma di nuovo in un fatto generale, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** lo elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, raccolte subito sopra la cronologia di una persona, un’organizzazione o un progetto, elenca quello che la tua Machine ha modificato o appreso: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o lo spostamento di un progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga è sbagliata, puoi correggerla direttamente dal menu **⋯**: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto dov’era. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Se la tua Machine ha aggiornato una persona oggi, accanto al suo nome nell’elenco Persone compare un puntino. In cima all’elenco compare anche **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
