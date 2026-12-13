---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat. Scopri chi aspetta una risposta e da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 1974470f66f820ed
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e solo tu puoi vederla. Riunisce le conversazioni dei tuoi account email e chat collegati, dalla più recente alla meno recente.

Ogni riga rimanda all’attività corrispondente in **Per te**, anche se la notifica è programmata per più tardi. Le attività in **In attesa di altri** hanno un’etichetta dedicata, che non compare se il titolo dell’attività inizia già con «In attesa di». Una promessa aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non compaiono sotto la conversazione, neanche dopo la chiusura.

Le email di Salesflare sono elencate sotto il nome del cliente e mostrano l’oggetto, come quelle di Gmail. Le conversazioni interne mostrano il nome dell’altra persona. Se l’ultima email ha generato un’attività contrassegnata come completata o come non necessaria, la riga rimanda comunque all’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente alla meno recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa che devi portare a termine.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** sono nella stessa riga. Sugli schermi stretti, scorri la riga lateralmente per raggiungerli. L’elenco **Posticipata** mostra sotto l’anteprima quando tornerà ogni conversazione, dalla più vicina alla più lontana.

**Attività** e **In attesa** dipendono da ciò che resta da fare, a prescindere da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e completate.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come completata o verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario. Se lo chiudi senza scegliere, la riga torna al suo posto. In una conversazione posticipata o completata, scorri verso sinistra per ripristinarla.

Sul computer, passa il puntatore su una riga o selezionala con la tastiera, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni sono nell’intestazione, accanto al menu **⋮** quando è visibile. Dopo una delle due azioni, scegli **Annulla** oppure, per una conversazione completata, **Riapri**.

Contrassegnare una conversazione come completata o posticiparla fa lo stesso con le [attività](cards.md) aperte collegate. **Segna come fatto** chiude la conversazione quando non restano attività collegate aperte.

Anche **Posticipa** di un’attività posticipa la conversazione. Quando tutte le attività aperte di una conversazione sono in **Più tardi**, a prescindere da dove le hai posticipate, la conversazione compare in **Posticipata**, non in **Attività** né in **In attesa**. Riaprendo l’attività o annullandone la posticipazione, riporti la conversazione al suo posto.

Quando termina la posticipazione, la conversazione e la relativa attività posticipata tornano in cima ai rispettivi elenchi. In Posta in arrivo, la conversazione viene ordinata in base all’ora in cui è tornata e mostra quell’ora. Finché non la apri, risalta come nuova e indica quando l’hai posticipata, per esempio «Posticipata 3 giorni fa».

Una conversazione aperta mostra, tra i messaggi e con l’ora in cui è avvenuta, l’azione che hai eseguito: «Posticipata fino a mer 15:11», «Tornata dalla posticipazione», «Posticipazione annullata», «Contrassegnata come completata», «Riaperta» e «Non serve». Queste informazioni valgono anche per le attività, a prescindere da dove hai scelto cosa fare: nella dashboard, su Telegram, con un’IA collegata o nell’app per le attività («Completata in Todoist»). Se l’app per le attività ripete una modifica, questa viene mostrata una sola volta.

Un nuovo messaggio in arrivo riporta la conversazione e le eventuali attività collegate posticipate, senza aspettare una revisione. Un’attività completata resta tale, a meno che il nuovo messaggio non richieda di nuovo il tuo intervento.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione anche lì e **Posticipa** la rimuove dalla posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica vale solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Sugli schermi larghi, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra sezione, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Nei fumetti delle chat e nelle email, i paragrafi sono separati da uno spazio. Un singolo a capo inizia una nuova riga senza aggiungere spazio. Potrebbe volerci un po’ prima che le email salvate meno recenti mostrino questa spaziatura: The Machine le aggiorna in background, a partire dalle email recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata quando è ripiegata.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione, anche se hai scritto tu per ultimo. Nei messaggi diretti di Slack, la risposta va al messaggio stesso, non a un thread. Se non puoi rispondere, la conversazione ti spiega perché.

Le risposte vengono inviate appena premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. L’ora della risposta compare quando il servizio la conferma. Alcuni servizi distanziano i messaggi inviati in successione o ti chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per annullare una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo di scrittura vuoto. Se hai già iniziato un’altra bozza o la risposta contiene file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice senza citare quello precedente, sia che tu apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il puntatore su uno dei due per vederlo per intero.

Un bordo sfumato in una tabella email indica che alcune colonne non sono visibili. Scorri lateralmente all’interno della tabella per vederle.

Nelle risposte alle email e su WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione compare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo con un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se è presente negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei messaggi WhatsApp che invii, un segno di spunta grigio indica che il messaggio è stato inviato, due segni di spunta grigi indicano che è stato consegnato e due segni di spunta evidenziati indicano che è stato letto. Se lo stato non è noto, viene mostrata solo l’ora. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa segni di spunta cerchiati, pieni quando il messaggio è stato letto. [Telegram](telegram-chats.md) usa un segno di spunta per i messaggi inviati e due per quelli letti. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che risulta letto. L’anteprima di Posta in arrivo mostra lo stesso segno quando compare nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il puntatore su un messaggio, tienilo premuto sul telefono oppure premi Tab fino a **Reagisci al messaggio** e poi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Escape per chiudere il selettore con la tastiera.

Seleziona di nuovo una delle tue reazioni per rimuoverla, quando l’app lo consente. Gmail invia la reazione come email e non puoi ritirarla dopo la consegna. Se non compare il selettore, il messaggio o la connessione non supporta l’invio di reazioni.

Se il messaggio originale non è visibile, una breve frase indica chi ha reagito e, se disponibile, cita parte del messaggio.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi le persone nella conversazione e le eventuali attività, foto, file e link correlati. Sugli schermi abbastanza larghi, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, inclusi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo di risposta per sapere chi riceverà il messaggio.

Nelle altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se noti, e altrimenti gli indirizzi. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove avevi interrotto la lettura.
