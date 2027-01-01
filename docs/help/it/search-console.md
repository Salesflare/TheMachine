---
title: Google Search Console
area: connections
summary: Scopri come vanno i tuoi siti nella Ricerca Google con Google Search Console. L’integrazione è in sola lettura.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: bb720ee1c56fd8ce
---
## Cosa legge

Per ogni sito che segui: clic, impressioni, percentuale di clic e posizione media giornaliera. Al momento della connessione importa gli ultimi 30 giorni, poi si aggiorna ogni giorno. Google impiega due o tre giorni perché i dati di una giornata si assestino, quindi i numeri più recenti risalgono a qualche giorno fa.

Ogni nuovo giorno aggiorna anche una panoramica degli ultimi 28 giorni: il confronto con i 28 precedenti, le ricerche e le pagine principali, e quelle che hanno guadagnato o perso chiaramente clic. Google esclude le ricerche poco frequenti, quindi la somma dei dati delle ricerche è inferiore al totale.

Puoi chiedere informazioni su questi numeri in chat o consultarli nella ricerca. Non diventano mai attività.

## Cosa può fare

Nulla in Search Console. Legge soltanto e non modifica mai i tuoi siti, le sitemap o gli utenti.

## Cosa richiede

L’autorizzazione a visualizzare i dati di Search Console nell’account Google che scegli. È un accesso separato: ciò che quell’account già gestisce qui, come la posta e il calendario, resta invariato.

È **Accedi con Google**, sulle Machine che ospitiamo e sul tuo computer, una volta [abbinato al tuo account](friends.md#a-machine-on-your-own-computer). Torni automaticamente. Un computer non abbinato usa la tua app Google.

## Collegala

1. Nella dashboard: **Connessioni**, **Statistiche**, Google Search Console.
2. Premi **Accedi con Google**, scegli l’account Google con cui accedi a Search Console e autorizza l’accesso.
3. Seleziona i siti da seguire, quanti ne vuoi, poi premi **Segui**. Sono già selezionati quelli che hanno ricevuto clic negli ultimi 28 giorni. Puoi seguire un solo sito alla volta.

Una **Proprietà di dominio** include un intero dominio e tutti i suoi indirizzi. Un **Prefisso URL** include solo gli indirizzi che iniziano esattamente con quello. Un indirizzo contenuto in un dominio del tuo elenco compare sotto di esso, non selezionato: i suoi accessi sono già conteggiati nei dati del dominio. Selezionalo anche per visualizzarlo separatamente. Ognuno ha i propri dati, quindi non sommarli.

L’elenco dei siti si apre automaticamente dopo l’accesso. L’hai chiuso? In Search Console, dentro **Connessioni**, trovi **Scegli i siti**. Non arrivano dati finché non hai scelto i siti.

Hai già effettuato la connessione con la tua app Google? Continuerà a funzionare. Quando scegli lo stesso account Google, **Riconnetti** passa a **Accedi con Google** e mantiene i siti e i dati attuali.

## Con la tua app Google

Solo su un computer non abbinato a un account. Anche `assistant connect search_console` si occupa di questo. Lascia selezionato **Lavoro** (oppure scegli **Personale**), premi **Collega**, scegli l’account Google, premi **Apri Google** e autorizza l’accesso.

Fallo nell’app di The Machine, sul telefono o sul computer: dopo aver autorizzato l’accesso, la procedura continua automaticamente. Lo stesso vale per un browser sul computer della Machine.

In un altro browser, premi **Apri nell’app di The Machine**: la configurazione continua nell’app e la pagina che hai lasciato si aggiorna automaticamente. Se non hai l’app, completa la procedura lì: autorizza l’accesso, poi copia l’indirizzo della pagina che non si apre e incollalo nella dashboard. Se l’app non si apre, la pagina mostra automaticamente questi passaggi.

Hai chiuso la pagina di Google o è passato un po’ di tempo? La configurazione è ancora aperta: premi **Apri di nuovo Google**.

Se compare un messaggio che dice che l’API di Search Console è disattivata nel tuo progetto Google Cloud, premi **Apri Google Cloud**. Accedi con l’account con cui hai creato la tua app Google, premi **Abilita**, attendi un minuto e poi premi **Riprova**. Se in seguito Google termina la sessione, Search Console in **Connessioni** ti chiederà di accedere di nuovo.

Il tuo sito è nuovo in Search Console? Google può impiegare qualche giorno prima di avere dati. La scheda lo segnala e i dati arrivano da soli.

## Cambia i siti

Apri Search Console in **Connessioni**, poi **Dettagli**, e premi **Cambia** accanto a **Siti**. Non devi accedere di nuovo. Un sito che deselezioni non riceve nuovi dati, ma quelli già presenti restano. **Riconnetti** serve solo per accedere di nuovo.

## Rimuovila

Nella dashboard: **Connessioni**, apri Search Console, **Dettagli**, poi **Disconnetti**. L’autorizzazione viene rimossa dalla tua Machine. I dati già importati restano.
