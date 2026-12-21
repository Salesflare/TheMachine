---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat. Scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-search.js, dashboard/inbox-actions.js, dashboard/inbox-views.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 3a37945628e129f1
---
## Cosa mostra Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha un’etichetta dedicata, che non compare se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, nemmeno dopo la loro chiusura.

Le email di Salesflare sono elencate con il nome del cliente e l’oggetto, come per Gmail. In una conversazione interna compare il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come fatta o non necessaria, la riga rimanda comunque all’attività con la relativa etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa di cui devi occuparti.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare un passo successivo.
- **Posticipata**, **Fatto** e **Tutti** si trovano nel pulsante **⋯** alla fine della riga. Dopo averne selezionata una, il pulsante ne mostra il nome. Sugli schermi stretti, anche **In attesa** può trovarsi lì. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che resta da fare, indipendentemente da chi ha scritto per ultimo. Il selettore dei canali filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

Anche la scelta tra **Lavoro** e **Personale** nella barra laterale filtra Posta in arrivo. Quando è attiva una delle due opzioni, sopra le conversazioni appare una riga, per esempio **Solo lavoro**. Tocca **Mostra tutto** per rivedere tutte le conversazioni.

Le conversazioni vengono classificate come Lavoro o Personale in base all’argomento, non solo all’account da cui arrivano. Una chat WhatsApp con un collega su un affare compare in Lavoro, mentre una chat di famiglia resta in Personale. La Machine considera l’area delle attività della conversazione e le persone coinvolte. Una chat di gruppo mista, o una chat di cui non riesce a determinare l’area, resta associata al suo account. Le email di un account di lavoro sono sempre in Lavoro.

Per cambiare area, apri la conversazione e scegli **Sposta in Lavoro** o **Sposta in Personale** dal menu **⋮**. Posta in arrivo mantiene la tua scelta. Cambia solo dove compare la conversazione: le sue attività mantengono la propria area e ciò che vede il tuo team non cambia.

## Cerca

Seleziona la lente d’ingrandimento nell’intestazione di Posta in arrivo e inizia a digitare un nome, un canale o un oggetto. Puoi digitare solo l’inizio di ogni parola. La ricerca trova anche le parole nei messaggi e mostra il messaggio corrispondente più recente per ogni conversazione. Apri un risultato, poi torna indietro per riprendere la ricerca da dove l’avevi lasciata.

La ricerca include le conversazioni aperte, posticipate e completate. I filtri per canale e per Lavoro o Personale restano attivi. Se ci sono corrispondenze fuori da questi filtri, scegli **Cerca ovunque** per rimuoverli.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata oppure verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi lascia andare. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. Su una conversazione posticipata o completata, scorri verso sinistra per riportarla indietro.

Sul computer, passa il puntatore su una riga o selezionala e scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni si trovano nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una delle due azioni, usa **Annulla** oppure, per una conversazione completata, **Riapri**.

Segnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. Completare l’ultima attività collegata segna come completata anche una conversazione email. Una chat, per esempio su WhatsApp, Signal, Telegram o Slack, resta in Posta in arrivo finché non segni come completata la chat stessa.

Posticipare un’attività posticipa solo l’attività, ovunque tu lo faccia: Attività, Telegram, l’app delle attività o una chat. La conversazione resta al suo posto in base ai messaggi, con una riga come «Attività posticipata fino a lun 09:00 · Invia la presentazione». Un’attività posticipata non viene conteggiata in **Attività** o **In attesa** finché non torna.

Quando termina il periodo di posticipo di una conversazione, questa torna vicino alla parte alta di Posta in arrivo. Viene posizionata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, risalta come nuova e mostra una riga con l’ora in cui l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Se qualcuno scrive in una conversazione posticipata, questa torna subito: in cima, all’ora di quel messaggio e come nuova finché non la apri. Le attività posticipate al suo interno restano posticipate fino all’orario previsto. I tuoi messaggi, le tue reazioni e le notifiche automatiche non la riportano indietro.

Una conversazione aperta mostra, tra i messaggi e con l’ora in cui è avvenuta, l’azione che hai eseguito: «Conversazione posticipata fino a mer 15:11», «Tornata dal posticipo», «Posticipo rimosso», «Segnata come completata», «Riaperta» e «Non serve». Questo vale anche per le sue attività, indipendentemente da dove hai scelto l’azione («Completata in Todoist», «Attività posticipata fino a lun 09:00»). Se un’app delle attività ripete una modifica, questa compare una sola volta.

Un’attività completata resta tale, a meno che un nuovo messaggio non richieda di intervenire di nuovo.

Se la connessione Gmail ha già l’autorizzazione a spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla Posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, e per Outlook e gli altri account email, la modifica si applica solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Su uno schermo ampio, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Se un messaggio di LinkedIn, X o Teams è arrivato prima tramite le [Notifiche Android](android.md), in fondo alla conversazione può comparire un’anteprima con un’etichetta. La tua Machine la mostra solo se riesce a capire a quale chat appartiene. Quando la connessione si aggiorna, l’anteprima viene sostituita dal messaggio completo.

Gli allegati di un messaggio [LinkedIn](linkedin.md) compaiono sotto il testo. Selezionane uno per aprire la conversazione in LinkedIn. Se l’ultimo messaggio contiene solo una foto, una GIF, un video o un messaggio vocale, l’anteprima in Posta in arrivo indica che cosa è stato allegato.

Le bolle delle chat e le email lasciano spazio tra i paragrafi. Un singolo a capo crea una nuova riga senza aggiungere spazio. Potrebbe volerci un po’ prima che le email salvate in precedenza mostrino questa spaziatura: The Machine le aggiorna in background, a partire dalle email più recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è chiusa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene inviata alla stessa conversazione, anche se hai scritto per ultimo. Nei messaggi diretti di Slack, la risposta va al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega il motivo.

Le risposte iniziano a essere inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. Chiudi e riapri la conversazione per vedere la risposta e sapere se è ancora in invio. L’ora della risposta compare quando il servizio ne conferma l’invio. Alcuni servizi distanziano i messaggi successivi o chiedono di attendere.

Se hai aperto la conversazione da un’attività, una risposta inviata viene conteggiata per quell’attività. Se l’hai aperta da Posta in arrivo, può essere conteggiata anche quando alla conversazione è collegata una sola attività chiara. **Apri** nella notifica di invio ti porta all’attività, se ce n’è una.

Scegli **Annulla** accanto a **In attesa di invio** per fermare una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio normale senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia che la apra da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai controlli. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte alle email e ai messaggi WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file sulla conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima dell’allegato prima di inviarlo.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione, poi premi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se negli appunti è presente come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, un segno di spunta grigio indica che il messaggio è stato inviato, due segni grigi indicano che è stato consegnato e due segni evidenziati indicano che è stato letto. Se lo stato è sconosciuto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Vedi [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, pieni quando il messaggio è stato letto. [Telegram](telegram-chats.md) usa un segno di spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che segnala come letto. L’anteprima in Posta in arrivo mostra lo stesso segno se è presente sull’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure raggiungi **Reagisci al messaggio** con Tab e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Se l’app lo consente, seleziona di nuovo una tua reazione per rimuoverla. Gmail invia la reazione come email e non è possibile ritirarla dopo la consegna. Se non compare un selettore, il messaggio o la connessione non supportano l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, se disponibile, cita una parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui puoi vedere chi partecipa alla conversazione e le eventuali attività, foto, file e link correlati. Se lo schermo è abbastanza ampio, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per vedere chi la riceverà.

Per le altre email con più partecipanti, l’intestazione della conversazione mostra i loro nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
