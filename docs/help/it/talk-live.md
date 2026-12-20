---
title: Parla dal vivo
area: cards
summary: Conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che dai il tuo consenso.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: b71a90ec653e27e0
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine ti risponde a voce. Puoi interromperla parlando.

Conosce questa attività: i suoi messaggi, la bozza e la chat, e può cercare informazioni sulle altre tue attività. Dille «segna come fatto», «posticipa a domani alle 9» o «non serve» e lo farà. Per annullare, dille subito «no, non così». Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

Nella barra trovi **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti; nell’ultimo minuto appare un conto alla rovescia. Puoi ricominciare per continuare.

## Parla di tutte le tue attività

Tocca **Parla** nella barra laterale (nel menu sul telefono). The Machine ti dice quante attività sono in attesa e le affronta una alla volta, nell’ordine in cui compaiono nell’elenco, partendo da quelle in **Per te**. Ti avvisa quando un’attività con stato **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività di cui si sta occupando appare in alto, con la bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività finisce nella sua chat. Ti segnala le nuove attività quando c’è una pausa. Dille «aggiungi un’attività per…» per aggiungerne una senza perdere il segno.

Quando ripulisce spam o newsletter, riassume ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutta spam», «tieni la seconda» o «salta» per lasciarla com’è. Ti ripete le scelte e le salva solo dopo un sì esplicito, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può completare a voce, per esempio Mantieni o Annulla per un abbonamento, l’accesso o una bozza da copiare, ti dice che devi usare lo schermo e passa oltre. Puoi comunque segnare l’attività come fatta o posticiparla.

Chiedile di una persona, un’organizzazione, un progetto, una riunione o una promessa: cercherà le informazioni e te le mostrerà. Può leggere i messaggi precedenti e successivi a un messaggio, oppure elencare i messaggi per mittente e data. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per tutto il resto, passa la domanda alla chat di una nuova attività e ti riferisce la risposta.

Ricorda le conversazioni precedenti. Chiedile «che cosa avevo deciso per il ritiro aziendale?» e ti dirà cosa hai deciso e quando. Questa funzione è disponibile solo con Parla nella barra laterale.

Nel frattempo puoi usare altre pagine: la barra resta in fondo e **Parla** ti riporta alla conversazione. Questa conversazione può durare fino a 30 minuti. Continua in background su computer e Android. Su iPhone si interrompe quando l’app non è più in primo piano.

## Sull’orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente dell’orologio tenuto premuto (dopo le [risposte immediate](wear-os.md#instant-answers)) avviano la funzione Parla completa della barra laterale: affronta le attività in **Per te** una alla volta e gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio puoi anche scegliere **Parla** per parlare solo di quella.

L’audio passa dal microfono e dall’altoparlante dell’orologio oppure, se collegati, dagli auricolari Bluetooth. La sessione dal vivo si svolge nell’app del telefono associato. Se il telefono non è collegato, l’orologio mostra **Telefono non connesso** e non avvia la conversazione.

Parlare dall’orologio non conta come aver visualizzato una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue le stesse identiche regole: le bozze vengono lette per intero, con tutti i Cc, i Ccn, l’oggetto, gli allegati e il testo; serve un sì esplicito; il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e si può gestire a voce; le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua anche a schermo spento e termina quando saluti. Consulta l’articolo [App per smartwatch Wear OS](wear-os.md).

## Fai una richiesta e invia con un sì

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine inoltra la richiesta alla chat dell’attività come se l’avessi digitata. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta cercando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce (a chi è indirizzata, con tutti i Cc e i Ccn, l’oggetto, gli eventuali allegati e il testo) e ti chiede, per esempio: «Invio questa risposta a Sam via email?». Puoi tenere il telefono in tasca. Dai un sì esplicito, per esempio «sì, inviala», e la bozza viene inviata.

- Invia esattamente la bozza che ha letto. Se ha omesso una persona, un Cc o un Ccn, un allegato, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se lo omette due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce (più di 4,000 caratteri o più di 20 persone), resta in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Senza un sì esplicito, non invia nulla.
- Se hai già visto o sentito una bozza, non la legge di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Dille «invia tutte quelle pronte» e ti dirà tutti i destinatari con un’unica domanda. Con un solo sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviata» e l’attività mostra **Inviato a** seguito dalla persona e dall’ora. Se l’invio non riesce, Parla ti dice perché. Puoi chiedere «è stata inviata?» in qualsiasi momento: verifica, non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, alla voce **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** su un briefing per una riunione (una funzione in anteprima, disattivata per impostazione predefinita) è l’eccezione: ti permette di provare con un interlocutore simulato, non salva nulla e non può cercare informazioni né inviare contenuti ([Calendario](calendar.md)).

## Requisiti

Parla dal vivo usa la voce di OpenAI. La tua Machine deve quindi avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI applica un costo al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Senza OpenAI, l’icona a forma d’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Non è stato possibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Non è stato possibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI e riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avvia di nuovo la conversazione. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
