---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: abe194e7b469125f
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la sua notifica è programmata per più tardi. Le attività in **In attesa di altri** hanno un’etichetta dedicata, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa ancora aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo essere state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente e l’oggetto viene mostrato come per Gmail. Nelle conversazioni interne viene mostrato il nome dell’altra persona. Se l’ultima email ha generato un’attività contrassegnata come completata o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il passo successivo.
- **Posticipata**, **Fatto** e **Tutti** si trovano dietro al pulsante **⋯** alla fine della riga. Dopo averne scelta una, il pulsante ne mostra il nome. Sugli schermi più stretti, anche **In attesa** può trovarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina.

**Attività** e **In attesa** dipendono da ciò che è ancora in sospeso, indipendentemente da chi ha scritto per ultimo. Il selettore dei canali filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Segna come completata o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere un orario, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala con il tasto Tab, poi scegli **Segna come completata** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Usa **Annulla** dopo una delle due azioni oppure **Riapri** su una conversazione completata.

Segnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Completare l’ultima attività collegata segna come completata anche una conversazione email. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: in Attività, su Telegram, nell’app per le attività o in una chat. La conversazione resta al suo posto, in base ai messaggi, e mostra una riga come «Attività posticipata fino a lun. 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna attiva.

Quando termina il periodo di posticipo di una conversazione, questa torna in cima a Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, è evidenziata come nuova e mostra una riga che indica quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, ed è segnata come nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la riportano in Posta in arrivo.

Una conversazione aperta mostra tra i messaggi cosa hai fatto e quando: «Conversazione posticipata fino a mer. 15:11», «Tornata dal posticipo», «Posticipo annullato», «Segnata come completata», «Riaperta» e «Non serve». Questo vale anche per le attività, ovunque tu abbia scelto l’azione («Completata in Todoist», «Attività posticipata fino a lun. 09:00»). Se l’app per le attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di intervenire di nuovo.

Se la connessione a Gmail dispone già dell’autorizzazione a spostare i messaggi, **Segna come completata** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Le bolle della chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, iniziando dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è ripiegata.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata alla stessa conversazione, anche se l’ultimo messaggio è tuo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non in un thread. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la successiva sincronizzazione di Posta in arrivo. L’orario della risposta compare quando il servizio la conferma. Alcuni servizi impongono un intervallo tra messaggi consecutivi o chiedono di attendere.

Se hai aperto la conversazione da un’attività, la risposta inviata viene conteggiata per quell’attività. Anche se rispondi da Posta in arrivo, la risposta può essere conteggiata quando c’è una sola attività in attesa chiaramente collegata al messaggio o alla conversazione email. **Apri** nella notifica di invio ti porta all’attività, se presente.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla qui.

Quando scrivi in una conversazione di WhatsApp o Signal, invii un messaggio normale senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se si trova negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi indicano che è stato consegnato e due segni di spunta evidenziati indicano che è stato letto. Se lo stato non è noto, viene mostrato solo l’orario. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, pieni quando il messaggio è stato letto. [Telegram](telegram-chats.md) usa un segno di spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio di cui segnala la lettura. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure seleziona **Reagisci al messaggio** con il tasto Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Escape per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non permette di ritirarla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, quando disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi i partecipanti e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza largo, resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, compresi i colleghi, ma non include te né la persona già mostrata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se disponibili, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dettagli di contatto. Torna indietro per riprendere da dove stavi leggendo.
