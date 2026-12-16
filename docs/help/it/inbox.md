---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat. Scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 8f0dfdabe12c4744
---
## Cosa mostra Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e solo tu puoi vederla. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta propria, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se c’è, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo essere state chiuse.

Le email di Salesflare compaiono sotto il nome del cliente, con l’oggetto come in Gmail. In una conversazione interna viene mostrato il nome dell’altra persona. Se dall’ultima email è nata un’attività segnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno ti deve una risposta o un prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano sotto il pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ciascuna conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che è ancora da fare, a prescindere da chi ha scritto per ultimo. Il selettore dei canali filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e fatte.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta, oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi solleva il dito. Con uno scorrimento più breve la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o fatta, scorri verso sinistra per riportarla indietro.

Sul computer, passa il puntatore su una riga o selezionala con il focus, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una di queste azioni, scegli **Annulla** oppure **Riapri** su una conversazione fatta.

Segnare una conversazione come fatta o posticiparla applica la stessa azione alle [attività](cards.md) aperte collegate. Quando completi l’ultima attività collegata, anche la conversazione email viene segnata come fatta. Una chat, ad esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non la segni come fatta.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app per le attività o in una chat. La conversazione resta al suo posto, determinato dai messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo, nella posizione corrispondente all’ora in cui è tornata, che viene anche mostrata. Finché non la apri, risalta come nuova e mostra una riga con l’ora del posticipo, ad esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito: in cima, nella posizione corrispondente all’ora del messaggio e come nuova finché non la apri. Le attività posticipate restano posticipate fino all’ora stabilita. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la riportano indietro.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata fino a mer 15:11», «Posticipo terminato», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Vale anche per le attività e per le azioni eseguite altrove («Fatta in Todoist», «Attività posticipata fino a lun 09:00»). Se l’app per le attività ripete una modifica, viene mostrata una sola volta.

Un’attività completata resta fatta, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione a spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla Posta in arrivo di Gmail fino al suo ritorno. Senza questa autorizzazione, la modifica vale solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Le chat e le email lasciano uno spazio tra i paragrafi. Un singolo ritorno a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, iniziando dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nella casella in fondo. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se l’ultimo messaggio è tuo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

La risposta parte quando premi **Invia**, senza aspettare la prossima sincronizzazione di Posta in arrivo. L’ora della risposta compare quando il servizio la conferma. Alcuni servizi impongono un intervallo tra un messaggio e l’altro o ti chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dal thread e il testo torna nella casella del messaggio vuota. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando compare **Invio…**, è troppo tardi per annullarla da qui.

Se scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Il bordo sfumato di una tabella in un’email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte alle email e su WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se è negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa spunte cerchiate, che diventano piene quando il messaggio viene letto. [Telegram](telegram-chats.md) usa una spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non consente di annullarla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non viene mostrato, una breve riga indica chi ha reagito e, quando disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui puoi vedere chi partecipa alla conversazione e le attività, le foto, i file e i link correlati. Se lo schermo è abbastanza largo, la sezione resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, compagni di squadra inclusi, ma non mostra te né la persona già indicata in alto. Controlla i destinatari nella casella di risposta per sapere chi riceverà la tua risposta.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove avevi lasciato la lettura.
