---
title: Persone
area: graph
summary: Tutte le persone con cui sei in contatto: la loro pagina, il riepilogo e la cronologia, e come aggiungere, modificare, unire o eliminare una persona.
code: graph.py, crm.py, bounces.py, enrichment.py, record_log.py, dashboard.html
order: 2
translated: da1345c41d6b01a7
---
Tutte le persone con cui sei in contatto, dalle più vicine, in base ai messaggi e alle riunioni. Newsletter, ricevute e altre email automatiche non aggiungono nessuno finché non rispondi. Le trovi sotto Mittenti nascosti, in fondo all’elenco: **Mostra come persona** aggiunge una persona all’elenco. I campi, i tag e l’importazione funzionano allo stesso modo in tutti e tre gli elenchi, ognuno con i propri filtri: vedi [Il Graph](graph.md).

Una casella condivisa (info@, assistenza clienti, il nome di un negozio) viene associata alla sua organizzazione, non a una persona, anche dopo che le hai scritto.

## La pagina di una persona

Inizia con foto, nome, titolo, organizzazione e luogo, seguiti da una riga che spiega come siete in contatto ("Parlate ogni giorno · ultimo contatto ieri · prossima riunione mar 27 ott"). Il contatto recente è indicato con espressioni come "proprio ora", "3 ore fa", "ieri" o "3 giorni fa"; per i contatti meno recenti viene mostrata una data. Passaci sopra con il puntatore per vedere la data esatta. Sotto trovi:

- **Contatto**: numeri di telefono e indirizzi email. Tocca un numero per chiamare o un indirizzo per scrivere, oppure **Copia**. Qui trovi anche il **Compleanno**, con l’indicazione della fonte (Google Contacts, Google Calendar, Facebook, le tue note o tu): vedi [Il Graph](graph.md#birthday).
- **Con te**: che ruolo ha per te, se è un contatto di Lavoro o Personale e la tua Fleet di famiglia o Fleet di lavoro, con **Vedi in Fleet**.
- **Anche su**: gli altri luoghi in cui parli con questa persona. **Slack** apre la persona in Slack oppure la conversazione più recente che avete avuto su Slack.
- **Persone** e **Progetti** di cui fa parte, **In sospeso tra voi** (promesse da entrambe le parti, con **Segna come fatto** e **Lascia perdere**) e la sua **Cronologia**.

Gli indirizzi e le chat di una persona vengono uniti automaticamente quando è chiaro che si tratta della stessa persona, per esempio un indirizzo email di lavoro e il suo indirizzo personale in CC. Succede anche quando una persona con cui chatti prenota una chiamata dal link che le hai inviato e la sua azienda o il suo cognome corrispondono.

Se la pagina mostra **Impossibile caricare questa pagina.**, tocca **Riprova**. Se continua a comparire, usa **Qualcosa non va?** in fondo alla pagina.

## Riepilogo

Poche righe in cima alla pagina di una persona che indicano cosa è stato deciso, chiesto, pianificato o promesso, e da chi. The Machine lo riscrive quando ci sono novità, solo per le persone con cui sei davvero in contatto, e verifica ogni riga prima di mostrarla. Di solito una volta al giorno, oppure entro poche ore quando cambia qualcosa che vi riguarda, per esempio una nuova scadenza o una richiesta ritirata.

Le informazioni vaghe vengono omesse. Se non c’è niente di specifico da dire, non viene mostrato alcun riepilogo. Ogni riga rimanda alla fonte: i messaggi di una stessa giornata condividono una data e indicano quanti sono; toccala per aprirli tutti insieme.

**Modifica** il riepilogo per esprimerti a modo tuo. Quando ci sono novità, The Machine mostra un **Aggiornamento suggerito**, con le opzioni **Usalo** e **Tieni la mia**. **Lascia che lo scriva The Machine** per affidarglielo di nuovo.

La preparazione alle riunioni usa il riepilogo, ma solo le righe pertinenti a quell’attività, di Lavoro o Personale. Resta sulla tua Machine: il tuo team non lo vede.

## Cronologia

Ogni pagina di una persona o di un’organizzazione ha una cronologia, dalla più recente alla meno recente: email, riunioni e relativi riepiloghi di Zoom, conversazioni di Intercom (con **Apri in Intercom**), chat di WhatsApp, Telegram, Slack, LinkedIn e X, attività, promesse e aggiornamenti dei progetti. I filtri in alto mostrano una fonte alla volta. **Mostra altro** carica gli elementi meno recenti.

Le riunioni future compaiono in cima, sotto **In arrivo**, dalla più vicina alla più lontana. **Mostra tutti i prossimi** visualizza le altre. In ogni riunione, ogni partecipante compare una sola volta. Se ci sono note o una trascrizione, trovi **Note** o **Trascrizione**: selezionale per leggerle.

Le tue cronologie sono private: il Graph del team mostra solo ciò che consentono le tue regole di condivisione. In una pagina, **Team** sopra la Cronologia aggiunge i contenuti condivisi dai colleghi, indicando chi li ha condivisi; **Miei** mostra solo i tuoi.

### Rispondi dalla cronologia

Seleziona un messaggio per leggerlo. Una chat si apre sul messaggio più recente; scorri verso l’alto per vedere quelli precedenti. **Rispondi** in fondo apre una finestra di risposta. La risposta a un’email viene inserita nella conversazione, con i campi **A** e **Oggetto** già compilati. La risposta a una chat viene inviata nella stessa chat, su LinkedIn, WhatsApp, Slack e così via. Sui tuoi messaggi trovi **Ricontatta**.

La risposta a una chat ha l’aspetto di un’app di messaggistica: la persona o il gruppo è in alto, la conversazione occupa la finestra e i messaggi più recenti sono in fondo. Scorri verso l’alto per leggere quelli precedenti. Scrivi nel campo in basso. Premi Invio o il pulsante di invio per inviare, oppure Maiusc+Invio per andare a capo. Sul telefono, Invio va a capo.

Sul telefono, il messaggio si apre in una schermata a parte. Tocca la freccia indietro in alto a sinistra o usa il tasto Indietro del telefono per tornare all’elenco da cui eri partito.

La risposta a un’email ha l’aspetto di un’app di posta. L’oggetto è in alto e la conversazione viene prima, così puoi leggerla. Premi **Rispondi** o **Rispondi a tutti** sotto la conversazione per scrivere. Usa la freccia accanto a **A** per aggiungere Cc e Ccn. Rimuovi una persona con la sua × oppure scrivi un indirizzo per aggiungerla. La firma viene inserita sotto il testo, mentre l’email a cui rispondi viene citata sotto, come nelle app di posta. Premi **•••** per visualizzarla.

Premi la stellina (**Crea una bozza per me**) per ottenere una bozza che puoi modificare. Non viene inviata finché non premi il pulsante di invio. Per **Invia più tardi**, premi la freccia accanto al pulsante di invio. Se chiudi la finestra senza inviare, il testo viene conservato per la prossima volta. Compare in Attività come qualsiasi messaggio inviato. Se non è possibile inviarlo, resta in un’attività, da cui puoi spedirlo.

**Rispondi** compare solo dove The Machine può inviare una risposta. Riunioni, notifiche e messaggi condivisi dai colleghi non hanno questa opzione.

## Lavoro e Personale

Le schede **Lavoro** e **Personale** elencano le persone in base al loro Tipo, indicato nella pagina. La scelta che fai tu (**Modifica**) ha la precedenza. In caso contrario, la tua famiglia e i tuoi amici, così come le persone che sono familiari o amiche per te (per esempio una moglie o un padre), sono Personali, indipendentemente dall’indirizzo da cui scrivono. Il tuo team non vede i contatti Personali.

## Aggiungi una persona

Usa **Nuova persona** in cima a Persone o **+** nella barra superiore sul telefono. Inserisci un nome e, se li conosci, un indirizzo email e un’organizzazione. Se nel tuo Graph c’è già una persona simile, il modulo la mostra per prima, così puoi aprire quella pagina. **Aggiungi** apre la nuova pagina.

Una persona che aggiungi resta nell’elenco anche se non ci sono ancora messaggi. Il primo messaggio che ricevi viene associato a quella persona.

## Modifica una persona

**Modifica**, in cima alla pagina, ti permette di cambiare nome, titolo, organizzazione, luogo, LinkedIn, numeri di telefono e indirizzi email, che ruolo ha per te e se è un contatto di Lavoro o Personale. Il campo **Note** serve a ricordare quello che vuoi; le note restano anche dopo un’unione. **Salva** conserva le modifiche, mentre **Annulla** lascia tutto com’era.

Le modifiche restano anche quando i dati della persona vengono cercati di nuovo, e dopo **Unisci** e **Annulla**. Svuota un campo per usare di nuovo il valore trovato. Se svuoti il nome, viene ripristinato quello usato nei suoi messaggi.

Per cambiare la foto, selezionala e scegli **Carica un’immagine**, una foto trovata per quella persona oppure **Rimuovi foto**. La foto resta sulla tua Machine.

## Unisci due persone

Quando due persone potrebbero essere la stessa, la loro pagina ti chiede se si tratta della stessa persona e in cima a Persone viene indicato il numero di possibili duplicati. **Rivedi** mostra le coppie sotto **Stessa persona?**. **Unisci** le unisce, includendo tutti i messaggi, le note, i ruoli e i progetti. **Non è la stessa** le mantiene separate. La tua risposta viene mostrata per qualche istante sulla coppia, che poi scompare dall’elenco. L’elenco scompare quando non ci sono più coppie da esaminare.

Una persona con un indirizzo che somiglia soltanto a uno che conosci, per esempio acme-corp.example e acmecorp.example, non viene mai proposta come la stessa persona. Solo tu puoi assegnarle un ruolo.

Un nome da solo non basta mai per unire persone di domini diversi, perché chiunque può scriverlo: due indirizzi con domini diversi vengono proposti solo se c’è un altro collegamento, per esempio se hanno gli stessi contatti o fanno parte di un progetto piccolo. Se coincide solo il nome proprio ("Sam" e "Sam Lee"), serve un’altra corrispondenza: la stessa azienda, lo stesso numero di telefono o lo stesso profilo LinkedIn.

Una persona che usa il tuo nome con un indirizzo che non è tuo non viene mai proposta. Aggiungi invece gli altri tuoi indirizzi in Impostazioni, alla voce [I tuoi indirizzi](settings.md#your-addresses).

Se coincide solo il nome proprio tra domini diversi, per esempio "Sam" e "Sam Lee", le persone vengono proposte solo se hanno lo stesso numero di telefono o lo stesso profilo LinkedIn.

Se coincide solo il nome proprio di una persona con quello di chi ha prenotato una riunione partendo da una chat, oppure se l’indirizzo appartiene a qualcuno che già conoscevi e solo la persona in chat dice che è suo, ti viene chiesta conferma. The Machine non apre mai un link per scoprirlo.

Un indirizzo condiviso, come info@ o una mailing list, non viene mai associato alle persone che lo usano per scrivere. Un contatto di lavoro esterno alla tua azienda e una chat personale con solo il nome in comune non vengono uniti automaticamente: vengono elencati come una coppia da verificare.

**Unisci tutti** unisce in una volta tutte le coppie nell’elenco, tranne quelle che hai contrassegnato con **Non è la stessa**. **Annulla** subito dopo le separa di nuovo tutte.

Per unire due persone manualmente, apri una delle loro pagine, poi seleziona **⋯**, **Stessa persona di…** e scegli l’altra persona. Nella pagina di una persona unita trovi il motivo sotto **Unita da**, con l’opzione **Annulla** per separarle di nuovo.

## Elimina definitivamente una persona

Nella sua pagina, apri il menu ⋯ e seleziona **Elimina definitivamente…**, poi **Elimina**. Verranno eliminati la persona e i dati che la tua Machine conosce su di lei: la scheda, gli indirizzi, i dettagli trovati, i messaggi scambiati solo tra voi e le note che la riguardano.

Le attività che la riguardano restano, ma il suo nome viene rimosso. La persona non verrà aggiunta di nuovo, neanche tramite un’importazione o un’attività per i compleanni di Facebook che riporta il suo nome o indirizzo. L’operazione non si può annullare.

## Email respinta

Quando un’email inviata a una persona viene respinta, il suo indirizzo mostra **Respinto** con la data e viene data la precedenza a un suo altro indirizzo. Le nuove bozze non vengono mai inviate a quell’indirizzo se ne è noto un altro. Se è l’unico indirizzo, la schermata di invio ti avvisa, ma puoi comunque inviare l’email.

Un’email viene considerata respinta quando il server di posta segnala che l’indirizzo non esiste oppure dopo 3 errori temporanei nell’arco di una settimana. L’avviso scompare quando la persona scrive di nuovo da quell’indirizzo o quando un’email inviata a quell’indirizzo viene consegnata.

## Titolo di lavoro e foto

Le persone con un indirizzo aziendale ricevono un titolo di lavoro, una foto, un profilo LinkedIn e la città, cercati come i [dati dell’organizzazione](organization-data.md). Su una Machine ospitata, la ricerca invia solo il loro nome e il dominio dell’azienda. Per le foto, Gravatar riceve un hash dell’indirizzo di lavoro, mai l’indirizzo stesso. Puoi disattivare la ricerca in **Impostazioni**, nella sezione Sicurezza: **Cerca i contatti di lavoro**.

In questo modo si interrompe anche la [ricerca sul web prima di una prima riunione](calendar.md#ready-for-your-meetings).

Questa opzione interrompe anche la lettura dei siti web prima di una prima riunione e la ricerca sul web (vedi [Preparati alle riunioni](calendar.md#ready-for-your-meetings)).

Quando la ricerca trova informazioni, la pagina mostra anche la descrizione personale, da quando la persona ricopre il ruolo attuale e i due ruoli precedenti. Anche la preparazione alle riunioni le usa, ma mostra la descrizione personale solo se la persona non ha una biografia.

Le informazioni sui tuoi contatti si arricchiscono con quelle che hanno già condiviso: titolo, telefono e fuso orario da Slack; biografia e luogo da X; titolo professionale e foto da LinkedIn; titoli professionali da Google Contacts e Salesflare; e la foto di un contatto da Salesflare, se Salesflare ne conserva una. Passa il puntatore sulla riga sotto il nome per vedere da dove proviene.

Outlook aggiunge le foto dei colleghi della tua organizzazione e dei tuoi contatti Outlook, oltre ai titoli professionali e alle aziende dei tuoi contatti ([Microsoft](microsoft.md#photos-of-colleagues-and-contacts)).

Le foto di WhatsApp e Telegram vengono aggiunte tramite la sincronizzazione di WhatsApp e la connessione alle chat di Telegram: fino a 50 al giorno per ciascun servizio, solo per le persone già presenti nel tuo Graph. Non viene inviato loro nulla. Un’importazione dei compleanni di Facebook aggiunge la foto del profilo di una persona che non ne ha una quando la salvi ([Routine](routines.md)). Tutto resta sulla tua Machine.

Nel [Graph del team](team-graph.md) di una Fleet di lavoro, una piccola copia della foto di lavoro viene aggiunta alla scheda condivisa della persona. Le foto da Google Contacts, WhatsApp, Telegram o Facebook, così come quelle che hai modificato o rimosso, non vengono mai condivise.

## Su di te

I tuoi indirizzi e numeri, compresi gli alias, corrispondono sempre a te e mai a una persona nel tuo Graph. Se cerchi te stesso o aggiungi una persona con uno dei tuoi indirizzi, si apre **Su di te**. Durante un’importazione, la tua riga viene ignorata.

Su di te elenca i tuoi indirizzi e la provenienza di ciascuno. Per modificarli, vai in **Impostazioni**, alla voce Account. Per inviare i tuoi recapiti a un collega o a un amico, seleziona **Condividi il mio contatto**. Vedi [Condividi un contatto](share-contact.md).

## Che ruolo ha per te

I ruoli che la tua Machine rileva nei tuoi messaggi compaiono nella pagina della persona sotto **Per te**, con solo le parole che indicano il ruolo, per esempio un titolo. Dire che qualcuno è il tuo commercialista o un tuo cliente non basta: serve anche una conferma da parte tua, per esempio nei tuoi messaggi o nelle riunioni che avete avuto. Non è necessario che tu dia conferma. Se qualcosa non va, **Modifica** nella pagina della persona corregge il ruolo, oppure puoi usare **⋯** sulla relativa riga in **Modifiche recenti**. La Machine impara dalle tue modifiche.

## Cosa sa di una persona

Nella pagina della persona trovi le informazioni che la riguardano, sotto **Informazioni note**. La sezione Apprendimento contiene quelle più generali. **Aggiungi** permette di aggiungerne un’altra con parole tue. Ogni informazione ha un menu:

- **Modifica** per modificarla direttamente.
- **Non riguarda** la persona per riportarla tra le informazioni generali, sotto **Apprendimento**, **Fatti**.
- **Rimuovi** per eliminarla ovunque.

## Modifiche recenti

**Modifiche recenti**, ripiegato subito sopra la cronologia di una persona, organizzazione o progetto, elenca cosa ha modificato o appreso la tua Machine: un ruolo, il luogo di lavoro, il rapporto tra due persone, un fatto o un cambiamento di progetto. Ogni riga mostra la data e la fonte. Tocca la fonte per leggere il messaggio.

Se una riga non è corretta, usa **⋯** per modificarla direttamente: **Modifica**, **Rimuovi**, **Non riguarda** la persona oppure **Annulla** per riportare un progetto alla posizione precedente. Vengono mostrate tre righe; **Mostra altro** visualizza le altre.

Nell’elenco Persone, un piccolo punto indica chi è stato aggiornato oggi dalla tua Machine. In cima all’elenco, **4 persone aggiornate oggi** mostra chi sono. Vedi [Il Graph](graph.md).

## Un’attività su una persona

**Nuova attività** nel menu **⋯** di una persona, un’organizzazione o un progetto crea un’attività che la riguarda.
