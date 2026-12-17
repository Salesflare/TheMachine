---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0b7f719fcb17cd1c
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha la propria etichetta, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo essere state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente e mostrano l’oggetto come quelle di Gmail. In una conversazione interna viene mostrato il nome dell’altra persona. Se dall’ultima email è nata un’attività segnata come completata o non necessaria, la relativa riga continua a rimandare all’attività e alla sua etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano dietro il pulsante **⋯** alla fine della riga. Dopo averne scelta una, il pulsante ne mostra il nome. Sugli schermi più stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina.

**Attività** e **In attesa** dipendono da ciò che resta da fare, a prescindere da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per riprendere la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per lavoro o personale restano attivi. Se i risultati si trovano al di fuori di questi filtri, seleziona **Cerca ovunque** per rimuoverli.

## Segna come completata o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata oppure verso sinistra per posticiparla. Scorri oltre il punto in cui l’icona si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve la riga torna al suo posto. Si apre il selettore dell’orario di posticipo; se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala con il focus, poi scegli **Segna come completata** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una delle due azioni, usa **Annulla** oppure **Riapri** su una conversazione completata.

Segnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Completare l’ultima attività collegata segna come completata anche una conversazione email. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app per le attività o in una chat. La conversazione resta al suo posto, in base ai messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, risulta nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Quando qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, e risulta nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario impostato. I tuoi messaggi e le tue reazioni, così come le notifiche automatiche, non la fanno tornare.

Una conversazione aperta mostra, tra i messaggi e all’ora in cui è successo, le azioni che hai fatto: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come completata», «Riaperta» e «Non serve». Qui sono incluse anche le attività, ovunque tu abbia scelto cosa fare («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se la tua app per le attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come completata** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Le bolle delle chat e le email lasciano uno spazio tra i paragrafi. Un singolo ritorno a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte partono quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. La risposta mostra l’ora quando il servizio la conferma. Alcuni servizi distanziano l’invio dei messaggi successivi o chiedono di aspettare.

Se hai aperto la conversazione da un’attività, una risposta inviata viene conteggiata per quell’attività. Da Posta in arrivo, una risposta può essere conteggiata anche quando c’è una sola attività in attesa chiara, collegata al messaggio o al thread email. Se c’è un’attività collegata, **Apri** nell’avviso di invio ti porta a quell’attività.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dal thread e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice senza citare quello precedente, sia che tu apra la chat da Posta in arrivo o da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per visualizzarle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo con un’immagine, il testo viene aggiunto alla risposta. L’immagine viene allegata solo se è negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato è sconosciuto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Vedi [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che diventano pieni quando il messaggio è stato letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una delle tue reazioni per rimuoverla, se l’app lo permette. Gmail invia la reazione come email e non permette di annullarla dopo la consegna. Se non compare un selettore, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi chi partecipa alla conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza largo, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già mostrata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Nelle altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se disponibili, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dati di contatto. Torna indietro per riprendere da dove stavi leggendo.
