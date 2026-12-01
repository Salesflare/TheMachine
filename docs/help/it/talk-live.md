---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo la tua conferma.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: eff30f82125089cc
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come al telefono. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare le tue altre attività. Dì «segna come fatto», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, dì subito «no, non così». Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta la lingua dell’app e quelle elencate nel browser. Tosse, rumori e parole in altre lingue non ricevono risposta e non compaiono nella trascrizione.

Nella barra trovi **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Dura fino a 10 minuti e nell’ultimo minuto compare un conto alla rovescia. Per continuare, ricomincia.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale (sul telefono, nel menu). The Machine ti dice quante attività sono in attesa e affronta una alla volta quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando è pronta un’attività segnata **In preparazione…**.

Parla ha una pagina dedicata: l’attività che sta gestendo compare in alto, con la bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare all’attività successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Ti segnala le nuove attività quando c’è una pausa. Dì «aggiungi un’attività per...» per aggiungerne una senza perdere il punto in cui eri.

Chiedile di cercare una persona, un’organizzazione, un progetto, una riunione o una promessa: troverà le informazioni e te le mostrerà. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra cosa, inoltra la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedile «cosa avevo deciso per il ritiro aziendale?» e ti dirà cosa hai deciso e quando. Solo Parla nella barra laterale lo fa.

Nel frattempo puoi usare altre pagine: la barra resta in basso e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

## Chiedi quello che ti serve e invia solo dopo aver detto di sì

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine inoltra la richiesta alla chat dell’attività come se l’avessi digitata. La chat segue le sue regole abituali.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te lo dice e ti indica dove ha trovato le informazioni.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando a chi è diretta, l’oggetto e il testo, poi ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi tenere il telefono in tasca. Dì chiaramente di sì, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se la bozza cambia, la legge e chiede di nuovo. Se non rispondi entro 3 minuti, la domanda scade.
- Se non dici chiaramente di sì, non viene inviato nulla.
- Una bozza che hai già visto o ascoltato non viene riletta. Ti chiede solo, per esempio: «La invio a Pat?».
- Dì «invia tutte quelle pronte» e nominerà tutti i destinatari con un’unica domanda. Un solo sì le invia tutte.
- Dopo il tuo sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure dì «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato.» e nell’attività compare **Inviato a** con il nome della persona e l’ora. Se l’invio non riesce, Parla ti spiega perché. Chiedi «è stata inviata?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Dì «fallo» per avviare The Machine sull’attività, come con **Fallo**. Dì «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, alla voce **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che viene detto compare nella chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI addebita il costo al minuto e la barra lo indica. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi verificare se Parla dal vivo è disponibile. Senza OpenAI, l’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla il tuo accesso a ChatGPT o la chiave OpenAI e riprova.
- **Parla ha impiegato troppo tempo ad avviarsi** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: ricomincia. Quello che è stato detto resta nella chat.
- Se ti dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
