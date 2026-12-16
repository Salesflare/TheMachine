---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: e425b920e653a40e
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e puoi vederla solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta dedicata, che non compare se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se presente, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo la loro chiusura.

Le email di Salesflare sono elencate con il nome del cliente e l’oggetto, come per Gmail. Le conversazioni interne mostrano il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano nel pulsante **⋯** alla fine della riga. Dopo averne scelto una, il pulsante ne mostra il nome. Sugli schermi più stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che è ancora in sospeso, indipendentemente da chi ha scritto per ultimo. Il selettore del canale restringe qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e fatte.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta o verso sinistra per posticiparla. Scorri oltre il punto in cui l’icona si ingrandisce, oppure scorri velocemente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Se scegli di posticipare, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o fatta, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala, quindi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, se visibile. Dopo una delle due azioni, scegli **Annulla** per annullarla oppure **Riapri** su una conversazione fatta.

Segnare una conversazione come fatta o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. **Segna come fatto** chiude la conversazione quando non restano attività collegate aperte.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app per gestire le attività o in una chat. La conversazione resta al suo posto, in base ai messaggi, e sotto compare una riga come «Attività posticipata fino a lun 09:00». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, è evidenziata come nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, e resta nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la fanno tornare.

Una conversazione aperta mostra tra i messaggi le azioni che hai fatto e l’ora in cui le hai fatte: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Questo vale anche per le attività, ovunque tu abbia fatto la scelta («Fatta in Todoist», «Attività posticipata fino a lun 09:00»). Se la tua app per gestire le attività ripete una modifica, questa compare una sola volta.

Un’attività completata resta fatta, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la toglie dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Nelle chat e nelle email, i paragrafi sono separati da uno spazio. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, viene inviata al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione spiega il motivo.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. L’ora della risposta compare quando il servizio la conferma. Alcuni servizi distanziano l’invio di messaggi consecutivi o chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando compare **Invio…**, è troppo tardi per annullarla qui.

Quando scrivi in una conversazione WhatsApp o Signal, il messaggio viene inviato senza citare quelli precedenti, sia che tu apra la chat da Posta in arrivo o da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore sopra un titolo o un nome per vederlo per intero.

Se il bordo di una tabella email è sfumato, significa che ci sono altre colonne fuori vista. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte a email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando compare **Rilascia per allegare** al centro della conversazione. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se si trova negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi indicano che è stato consegnato e due segni di spunta evidenziati indicano che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Consulta [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che diventano pieni quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure premi Tab fino a **Reagisci al messaggio** e poi Invio. Scegli un emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una delle tue reazioni per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non permette di annullarla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supportano l’invio di reazioni qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi chi partecipa alla conversazione e le attività, le foto, i file e i link correlati. Sugli schermi abbastanza larghi, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se disponibili, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dettagli di contatto. Torna indietro per riprendere da dove avevi interrotto la lettura.
