---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: c96b46204ef92f37
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. **Posta in arrivo** è attiva per impostazione predefinita e la puoi vedere solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha una propria etichetta. Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo la chiusura.

Le email di Salesflare sono elencate sotto il nome del cliente e mostrano l’oggetto come in Gmail. In una conversazione interna, vedi il nome dell’altra persona. Se dall’ultima email è nata un’attività segnata come completata o non necessaria, la relativa riga rimanda comunque all’attività e mostra la sua etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il passo successivo.
- **Posticipata**, **Fatto** e **Tutti** sono nella stessa riga. Sugli schermi stretti, scorri la riga di lato per raggiungerli. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina.

**Attività** e **In attesa** dipendono da ciò che deve ancora essere fatto, indipendentemente da chi ha scritto per ultimo. Il selettore dei canali filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata o verso sinistra per posticiparla. Scorri oltre il punto in cui l’icona si ingrandisce, oppure scorri rapidamente, poi lascia andare. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. In una conversazione posticipata o completata, scorri verso sinistra per riportarla indietro.

Sul computer, passa il puntatore su una riga oppure selezionala e scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, se visibile. Dopo una delle due azioni, scegli **Annulla** oppure, per una conversazione completata, **Riapri**.

Segnare una conversazione come completata o posticiparla ha lo stesso effetto sulle [attività](cards.md) aperte collegate. **Segna come fatto** chiude la conversazione quando non ci sono più attività collegate aperte.

Anche **Posticipa** di un’attività posticipa la conversazione. Quando tutte le attività aperte di una conversazione sono in **Più tardi**, indipendentemente da quando sono state posticipate, la conversazione si trova in **Posticipata**, non in **Attività** o **In attesa**. Se riapri o togli la posticipazione all’attività, anche la conversazione torna al suo posto.

Quando termina la posticipazione, la conversazione e l’attività posticipata tornano in cima ai rispettivi elenchi. In **Posta in arrivo**, la conversazione viene ordinata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, è evidenziata come nuova e mostra da quanto tempo l’avevi posticipata, per esempio «Posticipata 3 giorni fa».

Aprendo una conversazione, tra i messaggi trovi le azioni che hai eseguito e l’ora in cui le hai eseguite: «Posticipata fino a mer 15:11», «Tornata dalla posticipazione», «Posticipazione rimossa», «Segnata come completata», «Riaperta» e «Non serve». Questo vale anche per le attività, ovunque tu abbia fatto la scelta: nella dashboard, su Telegram, in un’IA collegata o nell’app delle attività, per esempio «Completata in Todoist». Se l’app delle attività ripete una modifica, la vedrai una sola volta.

Un nuovo messaggio in arrivo riporta la conversazione e le eventuali attività collegate posticipate, senza aspettare una revisione. Un’attività completata resta tale, a meno che il nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione a spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la toglie dalla posta in arrivo di Gmail fino al suo ritorno. Senza questa autorizzazione, la modifica vale solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Nei messaggi in chat e nelle email, i paragrafi sono separati da uno spazio. Un singolo ritorno a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata nella stessa conversazione. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte vengono inviate quando premi **Invia**, senza aspettare la successiva sincronizzazione di **Posta in arrivo**. La risposta mostra l’ora quando il servizio ne conferma l’invio. Alcuni servizi distanziano l’invio dei messaggi o ti chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere l’invio di una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, non puoi più annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio normale senza citare quello precedente, sia che apra la chat da **Posta in arrivo** sia che la apra da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore su uno dei due per visualizzarlo per intero.

Se il bordo di una tabella email è sfumato, significa che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se negli appunti è presente come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato è sconosciuto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Vedi [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa spunte cerchiate, che diventano piene quando il messaggio viene letto. [Telegram](telegram-chats.md) usa una spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che segnala come letto. L’anteprima di **Posta in arrivo** mostra lo stesso segno quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure premi Tab fino a **Reagisci al messaggio** e poi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non puoi rimuoverla dopo la consegna. Se il selettore non compare, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, quando disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi chi partecipa alla conversazione e le eventuali attività, foto, file e link correlati. Sugli schermi abbastanza larghi, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di **Posta in arrivo**. **Persone** elenca gli altri partecipanti, inclusi i colleghi, senza mostrare te o la persona già indicata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
