---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 6a30f9ad87314bf6
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e solo tu puoi vederla. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta dedicata, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non vengono mostrate sotto la conversazione, neanche dopo che sono state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente, con l’oggetto mostrato come per Gmail. Nelle conversazioni interne viene mostrato il nome dell’altra persona. Se dall’ultima email è nata un’attività contrassegnata come completata o non necessaria, la relativa riga rimanda comunque all’attività e mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano sotto il pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può trovarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che resta da fare, indipendentemente da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per riprendere la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri del canale e Lavoro o Personale restano attivi. Se ci sono risultati esclusi da questi filtri, seleziona **Cerca ovunque** per rimuoverli.

## Contrassegna come fatto o posticipa

Sul telefono, scorri una riga verso destra per contrassegnarla come completata oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Se scorri meno, la riga torna al suo posto. Si apre il selettore dell’ora per posticipare; se lo chiudi senza scegliere, la riga torna al suo posto. In una conversazione posticipata o completata, scorri verso sinistra per riportarla nell’elenco.

Sul computer, passa il puntatore su una riga o spostaci il focus, poi seleziona **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, quando è visibile. Dopo una delle due azioni, seleziona **Annulla** oppure **Riapri** in una conversazione completata.

Contrassegnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Completare l’ultima attività collegata contrassegna come completata anche una conversazione email. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non contrassegni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque lo fai: Attività, Telegram, la tua app di gestione delle attività o una chat. La conversazione resta nella posizione determinata dai suoi messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione» sotto la conversazione. Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna nell’elenco.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, viene evidenziata come nuova con una riga che indica quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Quando qualcun altro scrive in una conversazione posticipata, questa torna subito: all’inizio dell’elenco, in base all’ora del messaggio e come nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’ora indicata. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la riportano nell’elenco.

In una conversazione aperta, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata fino a mer 15:11», «Posticipo terminato», «Posticipo annullato», «Contrassegnata come completata», «Riaperta» e «Non serve». Sono incluse anche le azioni sulle relative attività, ovunque tu le abbia eseguite («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se l’app di gestione delle attività ripete una modifica, la vedrai una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, seleziona **Apri in Posta in arrivo** dal menu **⋮**, se disponibile.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati nei messaggi di [LinkedIn](linkedin.md) appaiono sotto il testo. Selezionane uno per aprire la conversazione su LinkedIn. Se l’ultimo messaggio contiene solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica che cosa è stato allegato.

Le chat e le email lasciano spazio tra i paragrafi. Un’interruzione di riga singola va a capo senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è ripiegata.

Per le email, seleziona **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata alla stessa conversazione, anche se l’ultimo messaggio era tuo. In un messaggio diretto di Slack, la risposta viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte iniziano a essere inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e controllare se è ancora in fase di invio. L’ora della risposta viene mostrata quando il servizio ne conferma l’invio. Alcuni servizi impongono un intervallo tra i messaggi successivi o ti chiedono di aspettare.

Se hai aperto la conversazione da un’attività, la risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando alla conversazione è collegata una sola attività chiara. Se è disponibile, **Apri** nell’avviso di invio ti porta all’attività.

Seleziona **Annulla** accanto a **In attesa di invio** per annullare una risposta. La risposta viene rimossa dal thread e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene allegati, seleziona **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, non puoi più annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice senza citare un messaggio precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono accorciati per lasciare spazio ai controlli. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione appare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione, poi premi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se è negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, pieni quando il messaggio è stato letto. [Telegram](telegram-chats.md) usa un segno di spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure spostati con Tab su **Reagisci al messaggio** e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Se l’app lo consente, seleziona di nuovo una tua reazione per rimuoverla. Gmail invia la reazione come email e non consente di annullarla dopo la consegna. Se il selettore non è disponibile, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le eventuali attività, foto, file e link correlati. Sugli schermi abbastanza larghi, resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già mostrata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, e altrimenti i loro indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dati di contatto. Torna indietro per riprendere da dove stavi leggendo.
