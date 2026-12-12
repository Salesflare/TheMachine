---
title: Posta in arrivo
area: getting-started
summary: Leggi e rispondi a email e chat, e scopri chi aspetta una risposta da chi.
covers: tab:conversations
code: machine/app/inbox.py, dashboard/inbox-view.js, dashboard/inbox-swipe.js, dashboard/events-reply-chat.js, dashboard/events-reply-transfer.js
order: 5
keywords: inbox, conversations, to do, waiting, snoozed, done, swipe, threads, delivery status, read receipts
translated: 063b8cd0ccd2f0f1
---
## Cosa trovi in Posta in arrivo

Apri **Posta in arrivo** nella barra laterale. Sul telefono, apri prima il menu. Posta in arrivo è attiva per impostazione predefinita e la vedi solo tu. Qui trovi, dalla più recente, le conversazioni dei tuoi account email e chat collegati.

Ogni riga rimanda alla relativa attività in **Per te**, anche se la notifica è programmata per più tardi. Un’attività in **In attesa di altri** ha la sua etichetta. Una promessa ancora aperta indica chi ha promesso cosa e, se disponibile, la data, con un link alla promessa. Le attività **Sembra fatto** non vengono mostrate sotto la conversazione, nemmeno dopo essere state chiuse.

Le email di Salesflare sono elencate sotto il nome del cliente e l’oggetto è mostrato come in Gmail. Nelle conversazioni interne è mostrato il nome dell’altra persona. Se l’ultima email ha generato un’attività segnata come fatta o come non necessaria, la riga rimanda comunque a quell’attività e ne mostra l’etichetta. Le altre fonti non mostrano le attività chiuse.

- **Posta in arrivo** mostra tutte le conversazioni aperte, dalla più recente.
- **Attività** mostra le conversazioni aperte con un’attività o una promessa di cui devi occuparti.
- **In attesa** mostra le conversazioni aperte in cui qualcuno deve ancora risponderti o fare il prossimo passo.
- **Posticipata**, **Fatto** e **Tutti** sono nella stessa riga. Su uno schermo stretto, scorri la riga di lato per raggiungerli. Nell’elenco **Posticipata**, le conversazioni sono ordinate dalla più vicina alla data di riapparizione; sotto l’anteprima trovi quando tornerà ciascuna.

**Attività** e **In attesa** dipendono da ciò che è ancora in sospeso, a prescindere da chi ha scritto per ultimo. Il selettore del canale filtra qualsiasi vista. **Tutti** include le conversazioni aperte, posticipate e fatte.

## Segna come fatto o posticipa

Sul telefono, scorri una riga verso destra per segnarla come fatta o verso sinistra per posticiparla. Continua a scorrere finché l’icona non si ingrandisce, oppure scorri rapidamente, poi rilascia. Con uno scorrimento più breve, la riga torna al suo posto. Quando posticipi, si apre il selettore dell’orario; chiudilo senza scegliere un orario e la riga tornerà al suo posto. In una conversazione posticipata o fatta, scorri verso sinistra per riportarla nell’elenco.

Sul computer, passa il cursore su una riga o spostaci il focus, poi scegli **Segna come fatto** o **Posticipa**. In una conversazione aperta, entrambe le azioni sono nell’intestazione, accanto al menu **⋮**, quando è disponibile. Dopo una delle due azioni, scegli **Annulla** per annullarla, oppure **Riapri** per riaprire una conversazione fatta.

Segnare come fatta o posticipare una conversazione fa lo stesso anche alle [attività](cards.md) aperte collegate. **Segna come fatto** chiude la conversazione quando non ci sono più attività collegate aperte.

Anche **Posticipa** di un’attività posticipa la conversazione. Quando tutte le attività aperte di una conversazione sono in **Più tardi**, indipendentemente da quando sono state posticipate, la conversazione si trova in **Posticipata**, non in **Attività** o **In attesa**. Riaprendo l’attività o togliendola da Posticipata, la conversazione torna nell’elenco.

Quando termina il periodo di posticipo, la conversazione e la relativa attività posticipata tornano in cima ai rispettivi elenchi. Un nuovo messaggio in arrivo fa ricomparire la conversazione e tutte le attività collegate posticipate, senza aspettare una verifica. Un’attività completata resta fatta, a meno che il nuovo messaggio non richieda di occupartene di nuovo.

Se la connessione a Gmail ha già l’autorizzazione per spostare i messaggi, **Segna come fatto** archivia la conversazione in Gmail e **Posticipa** la rimuove dalla Posta in arrivo di Gmail finché non torna. Senza questa autorizzazione, la modifica viene applicata solo in The Machine.

## Apri e rispondi

Seleziona una conversazione per aprirla. Su uno schermo largo, l’elenco resta a sinistra. Sul telefono, usa la freccia indietro per tornare all’elenco. Se hai aperto una conversazione da un’altra schermata, quando disponibile scegli **Apri in Posta in arrivo** dal menu **⋮**.

Nelle chat e nelle email, i paragrafi sono separati da uno spazio. Un singolo ritorno a capo va a capo senza aggiungere spazio. Le email salvate da tempo potrebbero impiegare un po’ a mostrare questa spaziatura: The Machine le aggiorna in background, partendo dalle email recenti. Nelle email, seleziona i tre puntini sotto una risposta per leggere la cronologia citata, se è compressa.

Per le email, scegli **Rispondi** o **Rispondi a tutti**. Nelle chat a cui puoi rispondere, scrivi nel campo in basso. Quando premi **Invia**, la risposta viene aggiunta alla stessa conversazione. Se non è possibile rispondere, la conversazione ti spiega il motivo.

Le risposte iniziano a essere inviate quando premi **Invia**, senza aspettare la sincronizzazione successiva di Posta in arrivo. L’orario viene mostrato quando il servizio conferma l’invio. Alcuni servizi distanziano l’invio di messaggi successivi o ti chiedono di aspettare.

Scegli **Annulla** accanto a **In attesa di invio** per interrompere l’invio di una risposta. La risposta viene rimossa dalla conversazione e il testo torna nel campo del messaggio vuoto. Se hai già iniziato un’altra bozza o la risposta include file, scegli **Modifica** per riaprire la bozza annullata. Quando la risposta mostra **Invio…**, è troppo tardi per annullarla da qui.

Quando scrivi in una conversazione WhatsApp o Signal, invii un messaggio semplice, senza citare quello precedente, sia che apra la chat da Posta in arrivo sia da un’attività.

I titoli lunghi delle conversazioni e i nomi dei mittenti vengono abbreviati per lasciare spazio ai comandi. Sul computer, passa il cursore su uno dei due per vederlo per intero.

Un bordo sfumato nella tabella di un’email indica che alcune colonne sono fuori vista. Scorri la tabella di lato per vederle.

Nelle risposte alle email e su WhatsApp, tocca la graffetta per scegliere un file, incolla uno screenshot nella risposta con Ctrl+V (Cmd+V su Mac) oppure trascina i file nella conversazione. Nell’app per telefono, tocca la fotocamera per scattare una foto. Controlla l’anteprima degli allegati prima di inviare.

Rilascia i file quando al centro della conversazione appare **Rilascia per allegare**. Per rimuovere un allegato, usa la × in alto a destra. Con la tastiera, premi Tab fino al pulsante di rimozione e poi Invio.

Quando incolli del testo insieme a un’immagine, il testo viene inserito nella risposta. L’immagine viene allegata solo se si trova negli appunti come file. Un link a un’immagine, da solo, non allega un file.

Nei tuoi messaggi WhatsApp, una spunta grigia indica che il messaggio è stato inviato, due spunte grigie che è stato consegnato e due spunte evidenziate che è stato letto. Se lo stato non è noto, viene mostrato solo l’orario. Aprire la chat qui non invia una conferma di lettura. Scopri di più su [WhatsApp](whatsapp.md#what-it-reads).

[Signal](signal-chats.md) usa spunte cerchiate, che diventano piene quando il messaggio è letto. [Telegram](telegram-chats.md) usa una spunta per l’invio e due per la lettura. [LinkedIn](linkedin.md) mostra **Visualizzato** sotto l’ultimo messaggio che segnala come letto. L’anteprima in Posta in arrivo mostra lo stesso simbolo quando è presente nell’ultimo messaggio.

## Reagisci a un messaggio

Passa il cursore su un messaggio, tienilo premuto sul telefono oppure spostati con Tab su **Reagisci al messaggio** e premi Invio. Scegli un’emoji o apri **Altre reazioni**. Premi Esc per chiudere il selettore con la tastiera.

Seleziona di nuovo una tua reazione per rimuoverla, quando l’app lo consente. Gmail invia la reazione come email e non è possibile ritirarla dopo la consegna. Se il selettore non è disponibile, il messaggio o la connessione non supporta l’invio di reazioni da qui.

Se il messaggio originale non è visibile, una breve riga indica chi ha reagito e, quando disponibile, ne cita una parte.

## Info sulla conversazione e persone

Apri **Info sulla conversazione** dall’intestazione o dal menu **⋮**. Qui trovi i partecipanti e le eventuali attività, foto, file e link collegati. Se lo schermo è abbastanza largo, il riquadro resta aperto a destra della conversazione.

Per le email di Salesflare, l’intestazione della conversazione e **Info sulla conversazione** mostrano lo stesso cliente di Posta in arrivo. **Persone** elenca gli altri partecipanti, compresi i colleghi, ma non tu né la persona già indicata in alto. Controlla i destinatari nel campo della risposta per sapere chi la riceverà.

Nelle altre email con più partecipanti, l’intestazione della conversazione mostra i nomi, se disponibili, e altrimenti gli indirizzi email. **Info sulla conversazione** mostra l’indirizzo di ogni partecipante.

Seleziona il nome o la foto di una persona in un messaggio o in **Info sulla conversazione** per vedere il suo [profilo](people.md) o i suoi recapiti. Torna indietro per riprendere da dove stavi leggendo.
