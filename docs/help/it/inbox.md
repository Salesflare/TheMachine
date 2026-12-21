---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: a95102850cf64b17
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta dedicata, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se è presente, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo la chiusura.

Le email di Salesflare sono elencate sotto il nome del cliente, con l’oggetto mostrato come in Gmail. Nelle conversazioni interne viene mostrato il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa di cui devi occuparti.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano nel pulsante **⋯** in fondo alla riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può trovarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più imminente.

**Attività** e **In attesa** si basano su ciò che è ancora da fare, indipendentemente da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

Anche le opzioni **Lavoro** e **Personale** nella barra laterale filtrano Posta in arrivo. Quando è attiva una delle due, sopra le conversazioni compare una riga, per esempio **Solo lavoro**. Tocca **Mostra tutto** per visualizzare di nuovo tutte le conversazioni.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per continuare la ricerca da dove eri rimasto.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per Lavoro o Personale restano attivi. Se ci sono corrispondenze al di fuori dei filtri, seleziona **Cerca ovunque** per rimuoverli.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta o verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Si apre il selettore dell’orario di posticipo; se lo chiudi senza scegliere, la riga torna al suo posto. In una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una delle due azioni, usa **Annulla** oppure, per una conversazione completata, **Riapri**.

Segnare una conversazione come fatta o posticiparla ha lo stesso effetto sulle [attività](cards.md) aperte collegate. Completare l’ultima attività collegata segna come fatta anche una conversazione email. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come fatta la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nell’app delle attività o in una chat. La conversazione resta dove la collocano i suoi messaggi, con una riga del tipo «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene collocata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, viene evidenziata come nuova e mostra una riga che indica quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, e resta nuova finché non la apri. Le attività posticipate restano tali fino all’orario previsto. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la fanno tornare.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Sono incluse anche le azioni sulle attività, ovunque tu le abbia eseguite («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se l’app delle attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail dispone già dell’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Su uno schermo ampio, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati dei messaggi di [LinkedIn](linkedin.md) vengono mostrati sotto il testo. Selezionane uno per aprire la conversazione in LinkedIn. Se l’ultimo messaggio contiene solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica cosa è stato allegato.

Le bolle delle chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Premendo **Invia**, la risposta viene inviata nella stessa conversazione, anche se hai scritto per ultimo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega il motivo.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e controllare se è ancora in invio. L’ora della risposta viene mostrata quando il servizio la conferma. Alcuni servizi distanziano l’invio di messaggi successivi o ti chiedono di aspettare.

Se hai aperto la conversazione da un’attività, una risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando c’è una sola attività chiaramente collegata alla conversazione. Se c’è un’attività, **Apri** nella notifica di invio ti porta a quell’attività.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere l’invio di una risposta. La risposta viene rimossa dal thread e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio normale, senza citare quello precedente, sia che tu apra la chat da Posta in arrivo o da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore sull’uno o sull’altro per vederli per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente nella tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se è negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni grigi che è stato consegnato e due segni evidenziati che è stato letto. Se lo stato è sconosciuto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Vedi [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che diventano pieni quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Se l’app lo consente, seleziona di nuovo una tua reazione per rimuoverla. Gmail invia la reazione come email e non permette di ritirarla dopo la consegna. Se il selettore non è disponibile, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non è mostrato, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza ampio, il pannello resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, compresi i colleghi, ma non include te né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
