---
title: Conversazione dal vivo
area: cards
summary: Una conversazione a voce con The Machine su un’attività, con la voce di OpenAI. Si svolge nella chat dell’attività e invia una bozza solo dopo che hai detto di sì.
covers: talk-live
code: talk_live.py, machine/gpt_live.py, helpers/talk-live-run.mjs, dashboard.html
order: 8
keywords: talk live, voice, conversation, speak, call, realtime, openai, chatgpt, gpt live
translated: bd93e33210c14fbd
---
## Inizia una conversazione

Nella chat di un’attività, tocca l’onda accanto al microfono e, se richiesto, consenti l’accesso al microfono. Quando la barra mostra **Dal vivo**, parla come durante una chiamata. The Machine risponde a voce. Puoi interromperla parlando.

Conosce questa attività: i suoi messaggi, la bozza e la chat. Può anche cercare informazioni sulle tue altre attività. Di’ «segna come fatto», «posticipala a domani alle 9» o «non serve» e lo farà. Per annullare, di’ «no, non quello» subito dopo. Gli orari seguono il fuso orario delle [Orario di lavoro](work-hours.md).

Ascolta nella lingua dell’app e nelle lingue indicate dal browser. Tosse, rumori e parole in altre lingue non ricevono risposta e non compaiono nella trascrizione.

La barra contiene **Silenzia** e **Termina**. Se saluti, la conversazione termina da sola. Può durare fino a 10 minuti; nell’ultimo minuto viene mostrato un conto alla rovescia. Puoi ricominciare per continuare.

## Parla di tutte le tue attività

Tocca **Parla** nella barra laterale, oppure nel menu sul telefono. The Machine ti dice quante attività sono in attesa e passa in rassegna quelle in **Per te**, una alla volta e nell’ordine mostrato nell’elenco. Ti avvisa quando un’attività con lo stato **In preparazione…** è pronta.

Parla ha una pagina dedicata: l’attività in corso è in alto, insieme alla bozza e a **Apri la chat**.

Chiedile di leggere una bozza, modificarla, posticiparla, segnarla come fatta o passare alla successiva. Quello che dici su un’attività viene aggiunto alla sua chat. Durante una pausa, ti segnala le nuove attività. Di’ «aggiungi un’attività per…» per aggiungerne una senza perdere il segno.

Quando riordini spam o newsletter, ti riassume ogni email in poche parole e ti chiede cosa fare. Rispondi come faresti con una persona: «segnala tutto come spam», «tieni la seconda» oppure «salta» per lasciarla com’è. Ripete le tue scelte e le salva solo dopo un sì esplicito, per esempio **Salva le scelte**. Prima di allora non cambia nulla.

Se un passaggio non si può fare a voce, per esempio scegliere Mantieni o Annulla per un abbonamento, accedere o copiare una bozza, ti dice che devi usare lo schermo e passa oltre. Puoi comunque segnare le attività come fatte o posticiparle.

Chiedile di una persona, un’organizzazione, un progetto, una riunione o una promessa: cercherà le informazioni e te le mostrerà. Può leggere i messaggi precedenti e successivi a un messaggio, oppure elencarli indicando chi li ha inviati e quando. Può anche scartare, rinominare o riaprire attività, comprese quelle in **Fatte / scartate**. Per qualsiasi altra richiesta, passa la domanda alla chat di una nuova attività e ti comunica la risposta.

Ricorda le conversazioni precedenti. Chiedi «cosa avevo deciso per il ritiro aziendale?» e ti dirà cosa avevi deciso e quando. Solo Parla nella barra laterale può farlo.

Nel frattempo puoi usare le altre pagine: la barra resta in fondo e **Parla** ti riporta alla conversazione. Questa conversazione può durare fino a 30 minuti. Su computer e Android continua in background. Su iPhone si interrompe quando l’app non è più sullo schermo.

Se ricarichi o chiudi la pagina, Parla termina. Se è ancora aperta su un altro dispositivo, scegli **Chiudilo e inizia qui**.

## Parla sul tuo orologio

Su un orologio Wear OS abbinato, **Parla** nella schermata principale, il riquadro **Parla** o il pulsante dell’assistente dell’orologio da tenere premuto, dopo le [risposte immediate](wear-os.md#instant-answers), avviano la funzione Parla completa della barra laterale. Passa in rassegna le attività in **Per te**, una alla volta, e gestisce bozze, ricerche, conversazioni precedenti, «fallo» e «segnala un bug». Aprendo un’attività sull’orologio, puoi anche scegliere **Parla** per parlare solo di quell’attività.

L’audio usa il microfono e l’altoparlante dell’orologio oppure, se collegati, gli auricolari Bluetooth. La sessione dal vivo si svolge nell’app sul telefono abbinato. Se il telefono non è connesso, l’orologio mostra **Telefono non connesso** e la sessione non si avvia.

Parlare sull’orologio non conta come visualizzare una bozza sullo schermo. Per leggerla, aprila sul telefono o sul computer.

L’invio segue le stesse regole: le bozze vengono lette per intero, con tutti i destinatari in Cc e Ccn, l’oggetto, i file e il testo. Serve un sì esplicito. Il conto alla rovescia di **Annulla** appare sullo schermo dell’orologio e può essere gestito a voce. Le bozze troppo lunghe restano in attesa sullo schermo. L’orologio mostra **Dal vivo**, l’attività in corso, **Silenzia**, **Termina** e il conto alla rovescia dell’ultimo minuto. La conversazione continua a schermo spento e termina quando saluti. Scopri di più nell’articolo [App Wear OS per smartwatch](wear-os.md).

## Fai richieste e invia dopo aver detto di sì

Chiedi qualcosa, per esempio «scrivi una risposta per dire che giovedì va bene», e The Machine invia la richiesta alla chat dell’attività come se l’avessi digitata. La chat segue le sue regole abituali.

La chat può anche cercare informazioni, per esempio gli orari di apertura di un negozio. Ti mostra che sta lavorando e intanto puoi continuare a parlare. Quando la risposta è pronta, The Machine te la comunica e ti dice dove l’ha trovata.

Per inviare una bozza, dillo. The Machine la legge ad alta voce, indicando a chi è indirizzata, tutti i destinatari in Cc e Ccn, l’oggetto, gli eventuali file e il testo. Poi ti chiede, per esempio: «Invio questa risposta via email a Sam?». Puoi farlo anche con il telefono in tasca. Di’ un sì esplicito, come «sì, inviala», e la bozza verrà inviata.

- Invia esattamente la bozza che ha letto. Se omette una persona, un destinatario in Cc o Ccn, un file, un importo, un «non» o la destinazione di un link, non invia nulla e ti dice cosa ha tralasciato. Se lo omette due volte, la bozza resta in attesa sullo schermo. Se la bozza cambia, la legge e te lo chiede di nuovo.
- Se una bozza è troppo lunga da leggere ad alta voce, più di 4.000 caratteri o con oltre 20 destinatari, resta in attesa sullo schermo. Se non rispondi a una domanda entro 3 minuti, la richiesta scade.
- Se non dai un sì esplicito, non invia nulla.
- Se hai già visto o ascoltato una bozza, non la rilegge. Ti chiede solo, per esempio, «La invio a Pat?».
- Lo stesso vale per gli altri passaggi di un’attività, come aggiungere eventi, invitare persone o modificare una segnalazione su Linear. Parla ti dice cosa succederà e un solo sì può confermare più operazioni.
- Se chiedi «cosa ho inviato?», legge il messaggio che è stato inviato.
- Alcune operazioni richiedono ancora lo schermo, per esempio accedere, inviare un modulo o passare il lavoro a un collega. Parla te lo dice e mostra il pulsante sulla scheda.
- Di’ «invia tutte quelle pronte» e ti elencherà i destinatari in un’unica domanda. Un solo sì le invia tutte.
- Dopo il sì, Parla mostra **Annulla** con un conto alla rovescia. Toccalo oppure di’ «annulla» o «aspetta».
- Dopo l’invio, Parla dice «Inviato» e nell’attività appare **Inviato a** seguito dal destinatario e dall’ora. Se l’invio non riesce, Parla ti spiega il motivo. Puoi chiedere «è stato inviato?» in qualsiasi momento: verifica, non tira a indovinare.

Puoi anche toccare **Approva**.

Di’ «fallo» per avviare The Machine sull’attività, come con **Fallo**. Di’ «segnala un bug» per inviare una segnalazione, come con **Segnala un bug** nella sezione Aiuto.

## Scegli una voce

In **Impostazioni**, **Generale**, alla voce **Input vocale**, scegli una **Voce** e tocca il pulsante di riproduzione per ascoltarla. **Cedar** è la voce predefinita. La voce Cove di ChatGPT non è disponibile.

## Una registrazione nella chat

Tutto quello che dici viene aggiunto alla chat dell’attività, sotto la voce **Conversazione dal vivo**, così puoi rileggerlo in seguito.

**Esercitati a voce** in un briefing per una riunione, una funzione in anteprima disattivata per impostazione predefinita, fa esercitare con un interlocutore simulato. Non conserva nulla e non può cercare informazioni né inviare contenuti ([Calendario](calendar.md)).

## Requisiti

Parla dal vivo usa la voce di OpenAI, quindi la tua Machine deve avere una di queste opzioni:

- Un account ChatGPT: incluso nei piani che lo prevedono.
- Una chiave API OpenAI: OpenAI addebita il costo al minuto e la barra te lo segnala. Se hai entrambe le opzioni, la tua Machine usa la chiave.

In **Impostazioni**, **Generale**, **Input vocale** puoi vedere se Parla dal vivo è disponibile. Senza OpenAI, l’icona dell’onda non appare. L’audio passa direttamente dal browser a OpenAI.

## Se non funziona

- **Il microfono è bloccato**: consenti l’accesso al microfono per questo sito nelle impostazioni del browser.
- **Il microfono è disattivato per The Machine**: nell’app desktop, attivalo nelle impostazioni del computer. Su Mac, vai in Impostazioni di Sistema, Privacy e sicurezza, Microfono.
- **Impossibile avviare il microfono**: potrebbe essere in uso da un’altra app. Chiudi quell’app e riprova.
- **Impossibile avviare Parla dal vivo**: controlla l’accesso al tuo account ChatGPT o la chiave OpenAI, poi riprova.
- **Parla ha impiegato troppo tempo ad avviarsi** oppure l’IA sulla tua Machine **non risponde**: riprova tra un minuto.
- **Parla dal vivo ha perso la connessione**: avviala di nuovo. Quello che hai detto resta nella chat.
- Se ti dice che non riesce a capire le tue parole, controlla il microfono oppure scrivi nella chat.
