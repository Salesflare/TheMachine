---
title: Parla dal vivo
area: cards
summary: Una conversazione vocale con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che dici di sì.
covers: talk-live
code: talk_live.py, talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: c29de216450f0302
---
## Avvia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come in una chiamata. The Machine risponde a voce. Parlale sopra per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare tra le tue altre attività. Di’ «segna come fatto», «posticipa a domani alle 9» o «non serve» e lo farà. Per annullare, di’ «no, non quello» subito dopo. Gli orari seguono il fuso orario delle tue [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Tosse, rumori e altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Di’ «arrivederci» e la conversazione terminerà da sola. Una conversazione dura fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Riavviala per continuare.

## Parla con tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa una alla volta a quelle in **Per te**, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata come **In preparazione…** è pronta.

La funzione Parla ha una pagina dedicata: l’attività attiva compare in alto, con la sua bozza e **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Ti segnala le nuove attività durante una pausa. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il segno.

Chiedi informazioni su una persona, un’organizzazione, un progetto, una riunione o una promessa: le cercherà e te le mostrerà. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, passa la domanda alla chat di una nuova attività e ti dice la risposta.

Ricorda le conversazioni precedenti. Chiedi «che cosa avevo deciso per l’incontro fuori sede?» e ti dirà cosa avevi deciso e quando. Solo la funzione Parla nella barra laterale fa questo.

Nel frattempo puoi visitare altre pagine: la barra resta in fondo e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Continua in background sui computer e su Android. Su iPhone si interrompe quando l’app non è più sullo schermo.

## Chiedi qualcosa e invia solo dopo aver detto di sì

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine lo passa alla chat dell’attività come se l’avessi scritto tu. La chat segue le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando a chi è indirizzata, ogni Cc e Bcc, l’oggetto, gli eventuali file e il testo, poi chiede, per esempio: «Invio questa risposta a Sam via email?». Puoi tenere il telefono in tasca. Di’ chiaramente di sì, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se tralascia una persona, un Cc o un Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se lo tralascia due volte, la bozza resta sullo schermo. Se la bozza cambia, la legge e chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce, più di 4.000 caratteri o con più di 20 persone, resta sullo schermo. Una domanda a cui non rispondi entro 3 minuti scade.
- Se non dici chiaramente di sì, non viene inviato nulla.
- Una bozza che hai già visto o sentito non viene riletta. Ti chiede solo, per esempio: «La invio a Pat?».
- Di’ «invia tutte quelle pronte» e ti dice i nomi di tutti in un’unica domanda. Basta un sì per inviarle tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Una volta inviata, Parla dice «Inviato» e l’attività mostra **Inviato a** quella persona con l’ora. Se l’invio non riesce, Parla ti spiega il motivo. Chiedi «è stato inviato?» in qualsiasi momento: verifica, non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, sotto **Input vocale**, scegli una **Voce** e tocca Riproduci per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Accesso a ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API di OpenAI: OpenAI la fattura al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Senza OpenAI, l’onda non viene mostrata. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi l’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso a ChatGPT o la chiave di OpenAI e riprova.
- **L’avvio di Parla richiede troppo tempo** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavviala. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
