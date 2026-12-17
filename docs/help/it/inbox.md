---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat. Scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: ea473693a2d8c289
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** dalla barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta specifica, che non viene mostrata se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo essere state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente e mostrano l’oggetto, come quelle di Gmail. Nelle conversazioni interne viene mostrato il nome dell’altra persona. Se dall’ultima email è nata un’attività contrassegnata come fatta o non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa di cui devi occuparti.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** si trovano dietro il pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti può spostarsi lì anche **In attesa**. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che è ancora da fare, a prescindere da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente di ogni conversazione. Apri un risultato, poi torna indietro per riprendere la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per Lavoro o Personale restano attivi. Se i risultati corrispondenti sono esclusi da questi filtri, seleziona **Cerca ovunque** per rimuoverli.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri velocemente, poi rilascia. Se scorri per una distanza minore, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il cursore su una riga o selezionala con il tasto Tab, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮**, se presente. Dopo una di queste azioni, scegli **Annulla** per annullarla oppure **Riapri** su una conversazione completata.

Segnare una conversazione come fatta o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Anche completare l’ultima attività collegata segna come fatta una conversazione email. Una chat, come WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come fatta la chat stessa.

Posticipare un’attività posticipa solo quell’attività, ovunque tu lo faccia: in Attività, Telegram, nella tua app di gestione delle attività o in una chat. La conversazione resta al suo posto in base ai messaggi e mostra una riga come «Attività posticipata a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna disponibile.

Quando termina il posticipo di una conversazione, questa torna vicino all’inizio di Posta in arrivo. Viene posizionata in base all’ora del ripristino e mostra quell’ora. Finché non la apri, risulta nuova e mostra una riga che indica quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito in cima, in base all’ora del messaggio, e risulta nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la fanno tornare.

Una conversazione aperta mostra, tra i messaggi e all’ora in cui sono avvenute, le azioni che hai eseguito: «Conversazione posticipata a mer 15:11», «Posticipo terminato», «Posticipo annullato», «Segnata come fatta», «Riaperta» e «Non serve». Questo vale anche per le relative attività, indipendentemente da dove hai scelto l’azione («Completata in Todoist», «Attività posticipata a lun 09:00»). Se l’app di gestione delle attività ripete una modifica, la vedrai una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi ampi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto la conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione potrebbe comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Le bolle delle chat e le email lasciano uno spazio tra i paragrafi. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Le email salvate da più tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, digita nel campo in fondo. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se eri tu ad aver scritto per ultimo. Nei messaggi diretti di Slack, la risposta viene inviata al messaggio stesso, non a una discussione. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte iniziano a essere inviate quando premi **Invia**, senza aspettare la prossima sincronizzazione di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e controllare se è ancora in fase di invio. L’ora della risposta viene mostrata quando il servizio ne conferma l’invio. Alcuni servizi distanziano l’invio di messaggi consecutivi o chiedono di attendere.

Se hai aperto la conversazione da un’attività, la risposta inviata viene conteggiata per quell’attività. Anche se apri la conversazione da Posta in arrivo, la risposta può essere conteggiata quando alla conversazione è collegata una sola attività evidente. Seleziona **Apri** sulla notifica di invio per passare all’attività, se presente.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere l’invio di una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare un messaggio precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il cursore su uno dei due per vederlo per intero.

Il bordo sfumato di una tabella email indica che alcune colonne non sono visibili. Scorri la tabella lateralmente per vederle.

Nelle risposte email e WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se negli appunti è presente come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa spunte cerchiate, che diventano piene quando il messaggio viene letto. [Telegram](telegram-chats.md) usa una spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio di cui segnala la lettura. L’anteprima di Posta in arrivo mostra la stessa spunta quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il cursore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una delle tue reazioni per rimuoverla, se l’app lo consente. Gmail invia la reazione come email e non permette di annullarla dopo la consegna. Se il selettore non è disponibile, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, ne cita una parte.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi chi partecipa alla conversazione e le eventuali attività, foto, file e link correlati. Sugli schermi abbastanza ampi, il pannello resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
