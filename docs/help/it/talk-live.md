---
title: Parla dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Funziona nella chat dell’attività e invia una bozza solo dopo che hai dato il tuo consenso.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: 78ab1884e9dba467
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e consenti l’accesso al microfono, se richiesto. Quando la barra mostra **Dal vivo**, parla come in una telefonata. The Machine ti risponde a voce. Puoi parlare mentre risponde per interromperla.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle altre tue attività. Di’ «segnala come completata», «posticipala a domani alle 9» o «non serve» e lo farà. Di’ «no, non questo» subito dopo per annullare. Gli orari seguono il fuso orario del tuo [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Colpi di tosse, rumori e altre lingue non ricevono risposta e non vengono inclusi nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Dura fino a 10 minuti, con un conto alla rovescia nell’ultimo minuto. Per continuare, ricomincia.

## Parla di tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta, nell’ordine in cui compaiono nell’elenco. Ti avvisa quando un’attività contrassegnata **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività su cui sta lavorando è in primo piano, con la relativa bozza e **Apri la chat**.

Puoi chiederle di leggere una bozza, modificarla, posticiparla, segnarla come completata o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Durante una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per...» per aggiungerne una senza perdere il segno.

Quando ripulisci spam o newsletter, ti riassume ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «tutto spam», «tieni la seconda» o «salta» per lasciarla com’è. Ti ripete le scelte e le salva solo dopo un sì chiaro, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non può essere completato a voce, per esempio Mantieni o Annulla per gli abbonamenti, un accesso o una bozza da copiare, ti dice che devi usare lo schermo e passa oltre. Puoi comunque segnare l’attività come completata o posticiparla.

Chiedile di cercare una persona, un’organizzazione, un progetto, una riunione o una promessa e troverà le informazioni da mostrarti. Può leggere i messaggi precedenti e successivi a un messaggio, oppure elencare i messaggi in base a chi li ha inviati e a quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra cosa, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti con te. Chiedile «cosa avevo deciso per la trasferta?» e ti risponderà, dicendoti anche quando ne avevi parlato. Questa funzione è disponibile solo con Parla nella barra laterale.

Nel frattempo puoi usare le altre pagine: la barra resta in fondo e **Parla** ti riporta alla conversazione. Questa conversazione dura fino a 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

Se ricarichi o chiudi la pagina, Parla termina. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Sul tuo orologio

Su un orologio Wear OS associato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente che si attiva tenendolo premuto (dopo le [risposte immediate](wear-os.md#instant-answers)) avviano la versione completa di Parla della barra laterale. Passa in rassegna le attività in **Per te** una alla volta e gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Se apri un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se presenti, gli auricolari Bluetooth collegati. La sessione dal vivo si svolge nell’app sul telefono associato. Se il telefono non è collegato, sull’orologio compare **Telefono non connesso** e la sessione non si avvia.

Parlare sull’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue esattamente le stesse regole: le bozze vengono lette per intero, con ogni Cc, Bcc, oggetto, file e testo. Serve un sì chiaro, il conto alla rovescia di **Annulla** compare sullo schermo dell’orologio e viene pronunciato a voce, e le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività corrente, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La sessione continua anche a schermo spento e termina quando saluti. Consulta [App per Wear OS](wear-os.md).

## Chiedi qualcosa e invia dopo aver dato il consenso

Chiedile di fare qualcosa, per esempio «scrivi una risposta dicendo che giovedì va bene», e The Machine passerà la richiesta alla chat dell’attività, come se l’avessi digitata tu. La chat seguirà le sue solite regole.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando, così puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo a voce. The Machine la legge (a chi è indirizzata, inclusi Cc e Bcc, l’oggetto, gli eventuali file e il testo) e ti chiede qualcosa come «Invio questa risposta a Sam via email?». Puoi farlo anche con il telefono in tasca. Di’ un sì chiaro, per esempio «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se tralascia una persona, un Cc o un Bcc, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se succede due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e ti chiede di nuovo il consenso.
- Se una bozza è troppo lunga da leggere a voce (oltre 4.000 caratteri o oltre 20 persone), resta in attesa sullo schermo. Se non rispondi entro 3 minuti, la richiesta scade.
- Senza un sì chiaro, non viene inviato nulla.
- Se hai già visto o ascoltato una bozza, non la legge di nuovo. Ti chiede solo qualcosa come «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività, come aggiungere eventi, invitare persone o inviare un modulo. Parla ti dice cosa succederà e un solo sì può confermare più azioni.
- Se chiedi «cosa ho inviato?», legge il messaggio inviato.
- Alcune azioni richiedono ancora lo schermo, per esempio accedere o passare il lavoro a un collega. Parla te lo dice prima e il pulsante si trova sulla scheda.
- Di’ «invia tutte quelle pronte» e ti dirà i nomi di tutte in un’unica domanda. Un sì le invia tutte.
- Dopo un sì, Parla mostra **Annulla** con un conto alla rovescia. Toccala oppure di’ «annulla» o «aspetta».
- Dopo l’invio, Parla dice «Inviato.» e nell’attività compare **Inviato a**, con la persona e l’ora. Se l’invio non è riuscito, Parla ti spiega perché. Chiedi «è stato inviato?» in qualsiasi momento: controlla e non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, alla voce **Input vocale**, scegli una **Voce** e tocca play per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, per poterlo rileggere in seguito.

**Esercitati a voce** su un briefing per una riunione (una funzione in anteprima, disattivata per impostazione predefinita) è un’eccezione: ti eserciti con un interlocutore simulato, non viene salvato nulla e non è possibile cercare informazioni o inviare messaggi ([Calendario](calendar.md)).

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un account ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI applica un costo al minuto, indicato nella barra. Se sono disponibili entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è pronto. Senza OpenAI, l’icona a forma d’onda non compare. L’audio passa direttamente dal browser a OpenAI.

## Se qualcosa non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono non è attivo per The Machine**: nell’app per computer, attivalo nelle impostazioni del computer. Su Mac: Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Non è stato possibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Non è stato possibile avviare Parla dal vivo**: controlla di aver effettuato l’accesso a ChatGPT o verifica la chiave OpenAI, poi riprova.
- **L’avvio di Parla ha richiesto troppo tempo** oppure **l’IA sulla tua Machine non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: riavvia la conversazione. Quello che hai detto resta nella chat.
- Se dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
