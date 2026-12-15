---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: eb30630a2d8ab3b5
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la puoi vedere solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha una propria etichetta, che non compare se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo essere state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente, con l’oggetto nello stesso formato usato per Gmail. In una conversazione interna compare il nome dell’altra persona. Se dall’ultima email è nata un’attività contrassegnata come fatta o come non necessaria, la riga rimanda comunque all’attività con la relativa etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa di cui devi occuparti.
- **In attesa** mostra le conversazioni aperte in cui qualcuno ti deve una risposta o un’azione successiva.
- **Posticipata**, **Fatto** e **Tutti** sono nella stessa riga. Sugli schermi stretti, scorri la riga di lato per raggiungerli. Nell’elenco **Posticipata**, sotto l’anteprima di ogni conversazione trovi quando tornerà, dalla più imminente alla più lontana.

**Attività** e **In attesa** dipendono da ciò che è ancora in sospeso, indipendentemente da chi ha scritto per ultimo. Il selettore del canale restringe qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e fatte.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta oppure verso sinistra per posticiparla. Scorri oltre il punto in cui l’icona si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. In una conversazione posticipata o fatta, scorri verso sinistra per riportarla indietro.

Sul computer, passa il puntatore su una riga o portaci il focus e scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, quando è visibile. Dopo una delle due azioni, scegli **Annulla** oppure, se la conversazione è fatta, **Riapri**.

Segnare una conversazione come fatta o posticiparla fa lo stesso anche alle [attività](cards.md) aperte collegate. **Segna come fatto** chiude la conversazione quando non ci sono più attività collegate aperte.

Posticipare un’attività posticipa solo l’attività, ovunque lo fai: in Attività, su Telegram, nella tua app di gestione delle attività o in una chat. La conversazione resta nella posizione determinata dai suoi messaggi, con una riga come «Attività posticipata fino a lun 09:00» sotto i messaggi. Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il periodo di posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, è evidenziata come nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito: in cima, in base all’ora di quel messaggio e come nuova finché non la apri. Le attività posticipate restano tali fino all’orario stabilito. I tuoi messaggi, le reazioni e le notifiche automatiche non la riportano indietro.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai fatto e l’ora in cui le hai fatte: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Questo vale anche per le sue attività, ovunque tu abbia scelto l’azione («Fatta in Todoist», «Attività posticipata fino a lun 09:00»). Se l’app di gestione delle attività ripete una modifica, questa compare una sola volta.

Un’attività completata resta fatta, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già il permesso di spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questo permesso, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Su uno schermo largo, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Le bolle della chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo crea una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, iniziando dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nella casella in basso. Quando premi **Invia**, la risposta va alla stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, la risposta va al messaggio stesso, non a una discussione. Se non puoi rispondere, la conversazione ti spiega perché.

L’invio della risposta inizia quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. La risposta mostra l’ora quando il servizio ne conferma l’invio. Alcuni servizi distanziano i messaggi successivi o ti chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nella casella del messaggio vuota. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, non puoi più annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che ci sono altre colonne fuori dalla schermata. Scorri di lato all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima dell’allegato prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se negli appunti è presente come file. Un link a un’immagine da solo non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni di spunta evidenziati che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Vedi [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che diventano pieni quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima di Posta in arrivo mostra lo stesso segno quando è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Escape per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non è possibile ritirarla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi i partecipanti alla conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza largo, la sezione resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, compagni di squadra inclusi, ma non tu né la persona già indicata in alto. Controlla i destinatari nella casella della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se disponibili, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dettagli di contatto. Torna indietro per riprendere da dove eri rimasto.
