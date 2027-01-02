---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, machine/app/archive_on_done.py, dashboard/todos-archive.js, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ad5e6e4d283846f0
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta specifica, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Per una promessa aperta, trovi chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo la chiusura.

Le email di Salesflare sono elencate sotto il nome del cliente e l’oggetto viene mostrato come per Gmail. Nelle conversazioni interne compare il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come completata o non necessaria, la relativa riga rimanda comunque all’attività con la sua etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Da fare** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il passo successivo.
- **Posticipata**, **Fatto** e **Tutti** si trovano dietro il pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi più stretti, anche **In attesa** può spostarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Da fare** e **In attesa** si basano su ciò che resta da fare, indipendentemente da chi ha scritto per ultimo. Il selettore del canale restringe qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

Anche l’opzione **Lavoro** o **Personale** nella barra laterale restringe Posta in arrivo. Quando una delle due è attiva, sopra le conversazioni compare una riga, per esempio **Solo lavoro**. Tocca **Mostra tutto** per rivedere tutte le conversazioni.

Le conversazioni vengono assegnate a Lavoro o Personale in base all’argomento, non solo all’account da cui arrivano. Una chat WhatsApp con un collega su un affare compare in Lavoro, mentre una chat di famiglia resta in Personale. The Machine si basa sull’area delle attività della conversazione e sulle persone che ne fanno parte. Le conversazioni di gruppo miste, o quelle di cui non riesce a determinare l’area, restano associate al loro account. Le email di un account di lavoro sono sempre in Lavoro.

Per cambiare area, apri la conversazione e scegli **Sposta in Lavoro** o **Sposta in Personale** dal menu **⋮**. Posta in arrivo ricorda la tua scelta. Cambia solo dove viene mostrata la conversazione: le sue attività mantengono la propria area e ciò che vede il tuo team non cambia.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per continuare la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per Lavoro o Personale restano attivi. Se ci sono corrispondenze al di fuori dei filtri, seleziona **Cerca ovunque** per rimuoverli.

## Segna come completata o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario; se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per riaprirla.

Sul computer, passa il puntatore su una riga o selezionala con il tasto Tab, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni sono nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una di queste azioni puoi selezionare **Annulla**, oppure **Riapri** su una conversazione completata.

Segnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte a essa collegate. Quando completi l’ultima attività collegata, anche la conversazione email viene segnata come completata, a meno che al suo interno non ci sia un messaggio più recente ancora da verificare. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: Attività, Telegram, la tua app per le attività o una chat. La conversazione resta nella stessa posizione in base ai suoi messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia le slide». Un’attività posticipata non viene conteggiata in **Da fare** o **In attesa** finché non torna disponibile.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. La posizione dipende dall’ora in cui è tornata e quell’ora viene mostrata. Finché non la apri, risalta come nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, con l’ora del messaggio e contrassegnata come nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le reazioni e le notifiche automatiche non la fanno tornare.

Quando apri una conversazione, tra i messaggi trovi le azioni che hai fatto e l’ora in cui le hai fatte: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo rimosso», «Segnata come completata», «Riaperta» e «Non serve». Sono incluse anche le azioni sulle attività, indipendentemente da dove le hai fatte («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se la tua app per le attività ripete una modifica, questa viene mostrata una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di occupartene di nuovo.

Se la connessione a Gmail ha già il permesso di spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza quel permesso, e per Outlook e gli altri account email, la modifica si applica solo in The Machine.

## Archivia l’email di un’attività completata

La funzione viene prima testata su alcune Machine. In questi casi, quando segni come completata l’ultima [attività](cards.md) di una conversazione email, ti viene chiesto: **Completato. Vuoi archiviare anche l’email?** Seleziona **Archivia** per togliere la conversazione dalla posta in arrivo di Gmail o Outlook. Se ignori il messaggio o lo chiudi con uno scorrimento, l’email resta lì.

Dopo aver archiviato due email, ti propone una volta di farlo sempre. Se chiudi la richiesta con uno scorrimento due volte di seguito o la ignori cinque volte, non te la mostrerà per 30 giorni. Puoi modificare l’impostazione in **Impostazioni**, **Generale**, **Archivia l’email quando la segno come completata**: **Chiedi**, **Sempre** o **Mai**. Con **Sempre**, quando segni come completata un’attività da Telegram, viene archiviata anche la conversazione.

Una conversazione resta nella posta in arrivo finché contiene qualcosa di aperto: un’altra attività, anche se posticipata, una promessa, una risposta in bozza, programmata o in invio, oppure un messaggio più recente che non hai letto. La tua Machine verifica di nuovo la situazione subito prima di spostare qualcosa. Se nel frattempo è arrivato qualcosa dopo **Completata e archiviata.**, ti avvisa una volta che l’email resterà nella posta in arrivo.

**Annulla** e **Riapri** ripristinano sia l’attività sia la conversazione. Le email che nel frattempo hai spostato o eliminato restano dove le hai messe.

La funzione è disponibile per Outlook se The Machine ha il permesso di inviare email da quell’account e per Gmail solo se la connessione ha già il permesso di spostare i messaggi. Per gli altri servizi non viene mostrata la richiesta. **Segna come fatto** su una conversazione direttamente in Posta in arrivo è un’azione separata: archivia l’email anche in Gmail, persino con **Mai**.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi ampi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, seleziona **Apri in Posta in arrivo** dal menu **⋮**, se disponibile.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati di un messaggio [LinkedIn](linkedin.md) compaiono sotto il testo. Selezionane uno per aprire la conversazione su LinkedIn. Se l’ultimo messaggio contiene solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica cosa è stato allegato.

Le bolle delle chat e le email lasciano uno spazio tra i paragrafi. Con un singolo a capo inizi una nuova riga senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Premendo **Invia**, la risposta viene inviata nella stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, la risposta va nella conversazione stessa, non in un thread. Se non è possibile rispondere, la conversazione ti spiega perché.

In una Fleet di lavoro, sopra il campo di testo può comparire un messaggio che indica che [un collega ha appena contattato](team-graph.md#before-you-write-to-someone) la persona a cui stai rispondendo.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e sapere se è ancora in invio. L’ora della risposta compare quando il servizio la conferma. Alcuni servizi distanziano l’invio di messaggi successivi o chiedono di aspettare.

Se hai aperto la conversazione da un’attività, una risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando la conversazione ha una sola attività chiaramente collegata. Se c’è un’attività, **Apri** nella notifica di invio ti porta a quell’attività.

Seleziona **Annulla** accanto a **In attesa di invio** per interrompere una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, seleziona **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare un messaggio precedente, sia che apri la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Se il bordo di una tabella email è sfumato, significa che ci sono altre colonne fuori schermo. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione, poi premi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se si trova negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi che è stato consegnato e due segni evidenziati che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, che si riempiono quando il messaggio viene letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima in Posta in arrivo mostra lo stesso segno quando è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure premi Tab fino a **Reagisci al messaggio** e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Per rimuovere la tua reazione, apri lo stesso riquadro e premi **Rimuovi reazione**, se l’app lo consente. Gmail invia la reazione come email e non può annullarla dopo la consegna. Se non compare il selettore, il messaggio o la connessione non supportano l’invio di reazioni da qui.

La reazione compare come una piccola emoji nell’angolo del messaggio a cui si riferisce, anche per le reazioni WhatsApp meno recenti. Se il messaggio non è ancora visibile, la reazione compare quando carichi i messaggi precedenti.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le relative attività, foto, file e link. Se lo schermo è abbastanza ampio, resta aperta a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente che vedi in Posta in arrivo. **Persone** elenca gli altri partecipanti, compresi i colleghi, ma non tu né la persona già mostrata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, oppure i loro indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi dati di contatto. Torna indietro per riprendere da dove stavi leggendo.
