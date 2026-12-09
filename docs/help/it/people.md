---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: b01faf8b8c158399
---
Tutte le persone con cui sei in contatto, dalla più vicina in poi, in base ai tuoi messaggi e alle tue riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi in Mittenti nascosti, sotto l’elenco: **Mostra come persona** ne aggiunge una. Campi, tag e importazioni funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con la foto, il nome, il titolo, l’organizzazione e il luogo della persona, seguiti da una riga che spiega come siete in contatto ("Vi sentite ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con diciture come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti più vecchi viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca uno di questi per chiamare o scrivere, oppure **Copia**. Qui trovi anche il **Compleanno** e la fonte (Google contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di lavoro o personale e se fa parte della tua Fleet o della tua famiglia, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre il suo profilo in Slack o la conversazione più recente che avete avuto lì.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse in entrambe le direzioni, con **Segna come completata** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono associati automaticamente quando è chiaro che si tratta della stessa persona, per esempio un’email di lavoro con il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato lì e l’azienda o il cognome corrispondono.

Se compare il messaggio **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, tocca **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

In cima alla pagina di una persona trovi poche righe su decisioni, richieste, piani o promesse, con i nomi di tutte le persone coinvolte. The Machine le riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e controlla ogni riga prima di mostrarla. Di solito una volta al giorno; entro poche ore se cambia qualcosa che le riguarda, come una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe non vengono mostrate. Se non c’è niente di specifico da dire, il riepilogo non compare. Ogni riga rimanda alla fonte: i messaggi dello stesso giorno sono raccolti sotto un’unica data, con il loro numero, e si aprono insieme.

Puoi **Modifica**re il testo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. Con **Lascia che lo scriva The Machine**, puoi restituirle il riepilogo.

La preparazione delle riunioni usa il riepilogo, ma solo le righe pertinenti al lato di quell’attività (Lavoro o Personale). Resta sulla tua Machine: il team non la vede.

## Cronologia

Ogni pagina di una persona e di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti sui progetti. I filtri in cima mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina in poi. **Mostra tutti i prossimi** mostra le altre. Per ogni riunione vengono indicate le persone presenti, una sola volta ciascuna. Se ci sono note o una trascrizione, compare **Note** o **Trascrizione**: fai clic per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondere dalla cronologia

Fai clic su un messaggio per leggerlo. Una chat a cui puoi rispondere si apre come chat, dalla cronologia, dalla ricerca o dalla posta in arrivo, con il campo di testo in basso. La risposta viene inviata nella stessa chat su LinkedIn, WhatsApp, Slack e così via. Un’email a cui puoi rispondere si apre nella conversazione, con **Rispondi** e **Rispondi a tutti** sotto il messaggio più recente. La risposta viene inviata nella stessa conversazione, con i campi **A** e **Oggetto** già compilati.

Nella posta in arrivo, fai clic o tocca una riga, oppure premi Invio, per aprirla nello stesso modo.

Una chat ha l’aspetto di un’app di messaggistica. In alto trovi la foto o le iniziali della persona con l’icona dell’app, il suo nome e, sotto, il nome dell’app. La conversazione occupa lo schermo, con il messaggio più recente in basso; scorri verso l’alto per vedere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante rotondo di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo e la tastiera si apre solo quando tocchi il campo.

Sul telefono, un messaggio si apre in una schermata a sé. Tocca la freccia indietro in alto a sinistra o usa il pulsante Indietro del telefono per tornare all’elenco da cui l’hai aperto.

Una risposta a un’email ha l’aspetto di un’app di posta. L’oggetto è in alto e la conversazione viene prima, così puoi leggerla. Premi **Rispondi** o **Rispondi a tutti** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere CC e CCN. Rimuovi una persona con la × oppure digita un indirizzo per aggiungerla. La firma viene inserita sotto il testo e l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Premi la scintilla (**Crea una bozza per me**) per generare una bozza che puoi modificare. Non viene inviato nulla finché non premi il pulsante di invio. Il menu **⋮** in alto a destra contiene **Apri in** per aprire il messaggio nell’app (WhatsApp, Gmail e così via) e **Invia più tardi**. Anche per i messaggi a cui non puoi rispondere trovi l’opzione **Apri in**.

Se chiudi la finestra senza inviare, il testo viene conservato per la volta successiva. Compare in Attività come qualsiasi messaggio che invii. Se non è possibile inviarlo, resta in un’attività, da cui puoi inviarlo.

**Rispondi** compare solo quando The Machine può inviare la risposta. Non è disponibile per riunioni, notifiche e messaggi condivisi dai colleghi.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al Tipo indicato nella loro pagina. La tua scelta (**Modifica**) ha la precedenza. Altrimenti, la tua famiglia e i tuoi amici, e le persone che sono familiari o amici per te (una moglie, un padre), sono considerati personali, a prescindere dall’indirizzo da cui scrivono. Il team non vede mai i contatti personali.

## Aggiungere una persona

Tocca **Nuova persona** in cima alla sezione Persone, oppure **+** nella barra in alto sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire la sua pagina. **Aggiungi** apre la nuova pagina.

La persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio che ricevi la collega ai tuoi contatti.

## Modificare una persona

**Modifica**, in cima alla sua pagina, ti permette di cambiare nome, titolo, organizzazione, luogo, profilo LinkedIn, numeri di telefono e indirizzi email, il ruolo che ha per te e la categoria Lavoro o Personale. Il campo **Note** serve per annotare ciò che vuoi ricordare; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** le annulla.

Le tue modifiche restano anche quando i dettagli vengono cercati di nuovo e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei messaggi.

Per cambiare la foto, fai clic su di essa e scegli **Carica un’immagine**, seleziona una foto trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unire due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima alla sezione Persone viene indicato il numero di possibili doppioni. **Rivedi** le mostra sotto **Stessa persona?**. **Unisci** le associa, mantenendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le tiene separate definitivamente. La tua scelta viene mostrata per un momento sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da controllare.

Una persona con un indirizzo che assomiglia soltanto a quello di un tuo contatto, come acme-corp.example rispetto a acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Il solo nome non basta mai per associare due persone di domini diversi, perché chiunque può scrivere un nome: due indirizzi di domini diversi vengono proposti solo se c’è un altro collegamento, per esempio le stesse persone o un progetto di piccole dimensioni. Per associare un nome proprio da solo ("Sam" e "Sam Lee") serve un elemento in più: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Non viene mai proposta una persona che usa il tuo stesso nome con un indirizzo che non è tuo. Aggiungi invece i tuoi altri indirizzi in Impostazioni, [I tuoi indirizzi](settings.md#your-addresses).

Quando corrisponde solo il nome proprio e i domini sono diversi, come con "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se corrisponde solo il nome proprio di una persona incontrata in una riunione organizzata da una chat, o se l’indirizzo appartiene a una persona che già conoscevi e solo la persona in chat dice che è il suo, ti viene chiesto di confermare. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che scrivono tramite quell’indirizzo. Un contatto di lavoro esterno alla tua azienda e una chat personale che hanno in comune solo il nome non vengono associati automaticamente: vengono mostrati come una coppia da controllare.

**Unisci tutti** unisce tutte le coppie dell’elenco in una volta sola, tranne quelle che hai contrassegnato con **Non è la stessa**. Se premi subito **Annulla**, le separa di nuovo tutte.

Per associare due persone manualmente, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. Nella pagina della persona risultante, la sezione **Unita da** spiega il motivo e include **Annulla** per separarle di nuovo.

## Eliminare definitivamente una persona

Nella sua pagina, apri il menu ⋯ e scegli **Elimina definitivamente…**, poi **Elimina**. La persona e le informazioni che la tua Machine ha su di lei vengono rimosse: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. Non verrà aggiunta di nuovo, nemmeno tramite un’importazione o un’attività sui compleanni di Facebook che riporti il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo è contrassegnato con **Respinta** e la data. Se è noto un altro suo indirizzo, questo viene mostrato per primo. Le nuove bozze non vengono mai inviate all’indirizzo respinto se ne è disponibile un altro. Se è l’unico, un avviso compare nella schermata di invio, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste o dopo 3 errori temporanei nell’arco di una settimana. L’avviso viene rimosso quando la persona scrive di nuovo da quell’indirizzo o quando un’email gli viene consegnata.

## Titolo professionale e foto

Per le persone con un indirizzo aziendale, vengono cercati il titolo professionale, la foto, il profilo LinkedIn e la città, come per i [dettagli dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca usa solo il loro nome e il dominio aziendale. Per cercare una foto, Gravatar riceve un hash del loro indirizzo di lavoro, mai l’indirizzo stesso. Per disattivare questa funzione, vai in **Impostazioni**, nella sezione Sicurezza, e disattiva **Cerca i contatti di lavoro**.

Così facendo, interrompi anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa impostazione disattiva anche la consultazione dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparazione delle riunioni](calendar.md#ready-for-your-meetings)).

Quando trova queste informazioni, la pagina della persona mostra anche la descrizione, da quando ricopre il ruolo attuale e i due ruoli precedenti. Anche i preparativi per le riunioni le usano, ma mostrano la descrizione solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono anche con i dati che hanno già letto: titolo, telefono e fuso orario da Slack, biografia e luogo da X, titolo e foto da LinkedIn, titoli professionali da Google contacts e Salesflare, e la foto di un contatto da Salesflare, se la conserva. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti di Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascuna app, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ha una foto, quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene condivisa con la scheda della persona. Le foto da Google contacts, WhatsApp, Telegram o Facebook, così come quelle che hai cambiato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, inclusi gli alias, appartengono sempre a te e non sono mai associati a una persona nel tuo Graph. Se cerchi te o aggiungi una persona usando uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

La sezione Su di te elenca i tuoi indirizzi e la loro provenienza. Per modificarli, vai in **Impostazioni**, nella sezione Account. Per inviare i tuoi contatti a un collega o a un amico, scegli **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine deduce dai tuoi messaggi compaiono nella pagina della persona, sotto **Per te**, con solo le parole che indicano il ruolo, come un titolo. Non basta che qualcuno dica di essere il tuo commercialista o cliente: serve anche un riscontro da parte tua, per esempio nei tuoi messaggi o nelle riunioni che avete. Non è necessario confermare. Se un’informazione è sbagliata, puoi correggerla con **Modifica** nella pagina della persona o con **⋯** sulla riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Le informazioni su una persona si trovano nella sua pagina, sotto **Informazioni note**; quelle generali si trovano in Apprendimento. **Aggiungi** ti permette di inserirne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** ti permette di cambiarla direttamente.
- **Non riguarda** la persona per riportarla tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** la elimina ovunque.

## Modifiche recenti

**Modifiche recenti**, nella sezione chiusa subito sopra la cronologia di una persona, un’organizzazione o un progetto, elenca ciò che la tua Machine ha modificato o imparato: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, il menu **⋯** ti permette di correggerla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona o **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** mostra le altre.

Se la tua Machine aggiorna qualcuno oggi, nella lista Persone compare un piccolo punto accanto al suo nome e in cima all’elenco viene mostrato **4 persone aggiornate oggi**, con i loro nomi. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività**, nel menu **⋯** di una persona, un’organizzazione o un progetto, crea un’attività che la riguarda.
