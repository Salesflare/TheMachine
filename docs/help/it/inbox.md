---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 0beaa69510b71300
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita ed è visibile solo a te. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per un momento successivo. Un’attività in **In attesa di altri** ha un’etichetta specifica, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo essere state chiuse.

Le email di Salesflare compaiono sotto il nome del cliente, con l’oggetto come nelle email di Gmail. Nelle conversazioni interne compare il nome dell’altra persona. Se dall’ultima email è nata un’attività contrassegnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui un’altra persona ti deve una risposta o un prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano dietro il pulsante **⋯** alla fine della riga. Dopo averne scelta una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina.

**Attività** e **In attesa** si basano su ciò che resta da fare, a prescindere da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

Anche la scelta **Lavoro** o **Personale** nella barra laterale filtra Posta in arrivo. Quando una delle due è attiva, sopra le conversazioni compare una riga che lo indica, ad esempio **Solo lavoro**. Tocca **Mostra tutto** per rivedere tutte le conversazioni.

Le conversazioni vengono classificate come Lavoro o Personale in base all’argomento, non solo all’account da cui arrivano. Una chat WhatsApp con un collega su un affare compare in Lavoro, mentre una chat di famiglia resta in Personale. The Machine si basa sull’area delle attività della conversazione e sulle persone che ne fanno parte. Una chat di gruppo con argomenti misti, o una chat che non riesce a classificare, resta nella categoria del suo account. Le email ricevute su un account di lavoro sono sempre in Lavoro.

Per cambiare categoria, apri la conversazione e scegli **Sposta in Lavoro** o **Sposta in Personale** dal menu **⋮**. Posta in arrivo memorizza la tua scelta. Cambia solo dove compare la conversazione: le relative attività mantengono la propria categoria e ciò che vede il tuo team non cambia.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare anche solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente per ogni conversazione. Apri un risultato, poi torna indietro per riprendere la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri del canale e di Lavoro o Personale restano attivi. Se i risultati corrispondono a conversazioni al di fuori di questi filtri, scegli **Cerca ovunque** per rimuoverli.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri velocemente, poi rilascia. Se scorri meno, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Su un computer, passa il puntatore su una riga o selezionala, poi scegli **Segna come fatto** o **Posticipa**. Nella conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Usa **Annulla** dopo una delle due azioni oppure **Riapri** su una conversazione completata.

Segnare una conversazione come fatta o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Completare l’ultima attività collegata segna come completata anche una conversazione email. Una chat, ad esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app per le attività o in una chat. La conversazione resta nella posizione determinata dai suoi messaggi e mostra una riga come «Attività posticipata a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna disponibile.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. La posizione dipende dall’ora del suo ritorno, che viene mostrata nella riga. Finché non la apri, risalta come nuova e indica quando l’hai posticipata, ad esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, e resta segnata come nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le reazioni e le notifiche automatiche non la riportano in cima.

Una conversazione aperta mostra tra i messaggi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Conversazione posticipata a mer 15:11», «Ripristinata dal posticipo», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Sono incluse anche le azioni sulle attività, ovunque tu le abbia eseguite («Fatta in Todoist», «Attività posticipata a lun 09:00»). Se la tua app per le attività ripete una modifica, questa compare una sola volta.

Un’attività completata resta fatta, a meno che un nuovo messaggio non richieda di nuovo un tuo intervento.

Se la connessione a Gmail dispone già dell’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione e **Posticipa** la rimuove dalla Posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, e per Outlook e altri account email, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Su uno schermo largo, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati dei messaggi di [LinkedIn](linkedin.md) compaiono sotto il testo. Selezionane uno per aprire la conversazione in LinkedIn. Se l’ultimo messaggio contiene solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica cosa è stato allegato.

Le chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata nella stessa conversazione, anche se hai scritto per ultimo. Nei messaggi diretti di Slack, la risposta va al messaggio stesso, non a una discussione. Se non puoi rispondere, la conversazione ti spiega perché.

L’invio della risposta inizia quando premi **Invia**, senza aspettare la successiva sincronizzazione di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e controllare se è ancora in invio. L’ora della risposta compare quando il servizio ne conferma l’invio. Alcuni servizi distanziano i messaggi consecutivi o chiedono di aspettare.

Se hai aperto la conversazione da un’attività, la risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando alla conversazione è collegata una sola attività chiara. Se c’è un’attività, **Apri** nella notifica di invio ti porta a quell’attività.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Scrivere in una conversazione WhatsApp o Signal invia un messaggio semplice, senza citare un messaggio precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono accorciati per lasciare spazio ai comandi. Su un computer, passa il puntatore su uno dei due per visualizzarlo per intero.

Il bordo sfumato di una tabella email indica che alcune colonne non sono visibili. Scorri orizzontalmente all’interno della tabella per vederle.

Nelle risposte alle email e ai messaggi WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se negli appunti è presente come file. Un link a un’immagine non allega il file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio significa che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato è sconosciuto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che si riempiono quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure seleziona **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non permette di annullarla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Una reazione compare come piccola emoji nell’angolo del messaggio a cui si riferisce, anche per le reazioni WhatsApp meno recenti. Se il messaggio non è ancora visibile, la reazione compare quando carichi i messaggi precedenti.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone che partecipano alla conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza largo, la sezione resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se disponibili, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dati di contatto. Torna indietro per riprendere la lettura da dove eri.
