---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat. Scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: f8c8450d70a47abd
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e solo tu puoi vederla. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Le attività in **In attesa di altri** hanno un’etichetta dedicata, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa ancora aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività contrassegnate come **Sembra fatto** non compaiono sotto la conversazione, neanche dopo la loro chiusura.

Le email di Salesflare sono raggruppate sotto il nome del cliente e mostrano l’oggetto come in Gmail. Nelle conversazioni interne compare il nome dell’altra persona. Se dall’ultima email è nata un’attività contrassegnata come completata o come non necessaria, la relativa riga continua a rimandare all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano nel pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante mostra il relativo nome. Sugli schermi più stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina.

**Attività** e **In attesa** si basano su ciò che è ancora in sospeso, indipendentemente da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Segna come completata o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata o verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri velocemente, poi rilascia. Se scorri meno, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario; se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per riaprirla.

Sul computer, passa il puntatore su una riga o selezionala, quindi scegli **Segna come completata** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, quando è visibile. Dopo una delle due azioni, scegli **Annulla** oppure **Riapri** sulla conversazione completata.

Segnare una conversazione come completata o posticiparla applica la stessa modifica alle [attività](cards.md) aperte collegate. **Segna come completata** chiude la conversazione quando non ci sono più attività collegate aperte.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app per le attività o in una chat. La conversazione resta nella posizione determinata dai suoi messaggi e mostra una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il periodo di posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, è evidenziata come nuova e mostra quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, ed è segnata come nuova finché non la apri. Le attività posticipate restano tali fino all’orario stabilito. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la riportano in cima.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come completata», «Riaperta» e «Non serve». Questo vale anche per le sue attività, indipendentemente da dove hai scelto l’azione («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se l’app per le attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di intervenire di nuovo.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come completata** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla Posta in arrivo di Gmail fino al suo ritorno. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi ampi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Nei messaggi in chat e nelle email, i paragrafi sono separati da uno spazio. Un singolo ritorno a capo va a capo senza aggiungere spazio. Potrebbe volerci un po’ prima che le email salvate in precedenza mostrino questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è ripiegata.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. In una chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se hai scritto per ultimo. In un messaggio diretto di Slack, la risposta va al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la successiva sincronizzazione di Posta in arrivo. L’ora della risposta viene mostrata quando il servizio la conferma. Alcuni servizi distanziano l’invio dei messaggi o chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta include file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare uno precedente, sia che tu apra la chat da Posta in arrivo sia che tu la apra da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vedere il testo completo.

Il bordo sfumato di una tabella email indica che ci sono altre colonne fuori dalla schermata. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione, poi premi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se è negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi indicano che è stato consegnato e due segni di spunta evidenziati indicano che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, pieni quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio di cui segnala la lettura. L’anteprima di Posta in arrivo mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure seleziona **Reagisci al messaggio** con Tab e premi Invio. Scegli un emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, quando l’app lo consente. Gmail invia la reazione come email e non permette di ritirarla dopo la consegna. Se il selettore non è disponibile, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, quando disponibile, ne cita una parte.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza ampio, il pannello resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
