---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, usando la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo consenso.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 42f5b9dd6bfcfcf7
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come in una chiamata. The Machine risponde a voce. Puoi interromperla parlando.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segna come fatta», «posticipala a domani alle 9» oppure «non serve» e lo farà. Di’ «no, non così» subito dopo per annullare. Gli orari seguono il fuso orario delle tue [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Colpi di tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra include **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Dura fino a 10 minuti e nell’ultimo minuto compare un conto alla rovescia. Per continuare, avviane un’altra.

## Parla con The Machine di tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e affronta una alla volta quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività su cui è attiva compare in alto, con la sua bozza e **Apri la chat**.

Puoi chiederle di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Durante una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il punto in cui sei.

Chiedi informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cercherà e te le mostrerà. Può leggere i messaggi appena prima e dopo un altro messaggio, oppure elencarli in base a chi li ha inviati e quando. Può anche scartare, rinominare o riaprire le attività, comprese quelle in **Fatte / scartate**. Per tutto il resto, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedi «cosa avevo deciso per l’incontro fuori sede?» e ti dirà cosa avevi deciso e quando. Solo Parla nella barra laterale può farlo.

Nel frattempo puoi usare le altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Sui computer e su Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

## Chiedi qualcosa e invia solo dopo aver dato il consenso

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine lo invierà alla chat dell’attività come se l’avessi digitato. La chat seguirà le sue normali regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te lo dice e ti indica dove ha trovato le informazioni.

Per inviare una bozza, chiedilo. The Machine la legge ad alta voce, compresi destinatari, Cc e Bcc, oggetto, eventuali file e testo, poi ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi farlo anche con il telefono in tasca. Dai un sì chiaro, come «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se ha tralasciato una persona, un Cc o un Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce, più di 4.000 caratteri o con più di 20 destinatari, resta sullo schermo. Una domanda a cui non rispondi entro 3 minuti scade.
- Se la risposta non è un sì chiaro, non viene inviato nulla.
- Una bozza che hai già visto o sentito non viene letta di nuovo. Ti chiede solo, per esempio: «La invio a Pat?».
- Di’ «invia tutte quelle pronte» e ti dirà tutti i destinatari in un’unica domanda. Un solo sì le invia tutte.
- Dopo il sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato.» e l’attività mostra **Inviato a** quella persona, con l’ora. Se l’invio non riesce, Parla ti spiega perché. Puoi chiedere «è stata inviata?» in qualsiasi momento: controllerà, senza tirare a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, sotto **Generale**, apri **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto ciò che viene detto compare nella chat dell’attività, sotto la voce **Conversazione dal vivo**, così potrai rileggerlo in seguito.

## Requisiti

Parla dal vivo usa la voce di OpenAI. La tua Machine deve quindi avere una di queste opzioni:

- Accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo in base ai minuti e la barra lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, sotto **Generale**, apri **Input vocale** per vedere se Parla dal vivo è pronto. Se OpenAI non è disponibile, l’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’altra app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave OpenAI, poi riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavvialo. Quello che è stato detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
