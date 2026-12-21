---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e75b80f0b2ccfa7b
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Qui trovi le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta dedicata, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se c’è, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo essere state chiuse.

Le email di Salesflare vengono mostrate sotto il nome del cliente, con l’oggetto come per Gmail. Nelle conversazioni interne viene mostrato il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui un’altra persona deve risponderti o fare il passo successivo.
- **Posticipata**, **Fatto** e **Tutti** si trovano sotto il pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che resta da fare, indipendentemente da chi ha scritto per ultimo. Il selettore dei canali filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

Anche le opzioni **Lavoro** e **Personale** della barra laterale filtrano Posta in arrivo. Quando una è attiva, sopra le conversazioni appare una riga che lo indica, per esempio **Solo lavoro**. Tocca **Mostra tutto** per rivedere tutte le conversazioni.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per continuare la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per Lavoro o Personale restano attivi. Se ci sono risultati che non rientrano nei filtri, seleziona **Cerca ovunque** per rimuoverli.

## Segna come completata o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata o verso sinistra per posticiparla. Scorri oltre il punto in cui l’icona si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più corto, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala e scegli **Segna come completata** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, quando è visibile. Dopo una di queste azioni, scegli **Annulla**. Per una conversazione completata, puoi anche scegliere **Riapri**.

Segnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Quando completi l’ultima attività collegata, anche la conversazione email viene segnata come completata. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: Attività, Telegram, la tua app di gestione delle attività o una chat. La conversazione resta nella posizione determinata dai suoi messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio dell’elenco di Posta in arrivo. La posizione dipende dall’ora in cui è tornata e quell’ora viene mostrata. Finché non la apri, risalta come nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se un’altra persona scrive in una conversazione posticipata, questa torna subito: appare in cima, in base all’ora del messaggio, e resta nuova finché non la apri. Le attività posticipate collegate restano posticipate fino all’ora impostata. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la fanno tornare.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come completata», «Riaperta» e «Non serve». Sono incluse anche le azioni sulle attività, ovunque tu le abbia eseguite («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se la tua app di gestione delle attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come completata** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, e per Outlook e gli altri account email, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, scegli **Apri in Posta in arrivo** dal menu **⋮**, se disponibile.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può apparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati dei messaggi di [LinkedIn](linkedin.md) compaiono sotto il testo. Selezionane uno per aprire la conversazione su LinkedIn. Se l’ultimo messaggio è solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica cosa è stato allegato.

Le chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare gli spazi: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è ripiegata.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata nella stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

La risposta parte quando premi **Invia**, senza aspettare la prossima sincronizzazione di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e controllare se è ancora in invio. L’ora della risposta appare quando il servizio ne conferma l’invio. Alcuni servizi distanziano i messaggi inviati di seguito o ti chiedono di aspettare.

Se hai aperto la conversazione da un’attività, una risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando c’è una sola attività chiaramente collegata alla conversazione. Se c’è un’attività, seleziona **Apri** nell’avviso di invio per raggiungerla.

Seleziona **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene allegati, seleziona **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, non puoi più annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri la tabella di lato per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione appare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione, poi premi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se si trova negli appunti come file. Un link a un’immagine da solo non allega alcun file.

Nei tuoi messaggi WhatsApp, una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa spunte cerchiate, che diventano piene quando il messaggio è letto. [Telegram](telegram-chats.md) usa una spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno se è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Se l’app lo consente, seleziona di nuovo una delle tue reazioni per rimuoverla. Gmail invia la reazione come email e non puoi rimuoverla dopo la consegna. Se non c’è un selettore, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le eventuali attività, foto, file e link collegati. Se lo schermo è abbastanza largo, le informazioni restano aperte a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già mostrata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se disponibili, altrimenti i loro indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove avevi lasciato.
