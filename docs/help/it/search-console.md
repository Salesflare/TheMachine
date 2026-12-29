---
title: Google Search Console
area: connections
summary: Scopri come vanno i tuoi siti nella Ricerca Google con Google Search Console. L’integrazione è in sola lettura.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: b710bafa4e20806c
---
## Cosa legge

Per ogni sito che segui: clic, impressioni, percentuale di clic e posizione media giornaliera. Al momento della connessione importa gli ultimi 30 giorni, poi si aggiorna ogni giorno. Google impiega due o tre giorni perché i dati di una giornata si assestino, quindi i numeri più recenti risalgono a qualche giorno fa.

Ogni nuovo giorno aggiorna anche una panoramica degli ultimi 28 giorni: il confronto con i 28 precedenti, le ricerche e le pagine principali, e quelle che hanno guadagnato o perso chiaramente clic. Google esclude le ricerche poco frequenti, quindi la somma dei dati delle ricerche è inferiore al totale.

Puoi chiedere informazioni su questi numeri in chat o consultarli nella ricerca. Non diventano mai attività.

## Cosa può fare

Nulla in Search Console. Legge soltanto e non modifica mai i tuoi siti, le sitemap o gli utenti.

## Cosa richiede

L’autorizzazione a visualizzare i dati di Search Console nell’account Google che scegli. È un accesso separato: ciò che quell’account già gestisce qui, come la posta e il calendario, resta invariato.

Funziona su una Machine sul tuo computer, una volta collegati Gmail o Google Calendar con la tua app Google. Per ora non è disponibile sulle Machine che ospitiamo.

## Collegala

1. Nella dashboard: **Connessioni**, **Statistiche**, Google Search Console. Sul tuo computer, `assistant connect search_console` fa lo stesso.
2. Lascia selezionato **Lavoro** (o scegli **Personale**) e premi **Collega**.
3. Scegli l’account Google che usi per aprire Search Console, premi **Apri Google** e autorizza l’accesso.
4. Seleziona i siti che vuoi seguire, tutti quelli che vuoi, e premi **Segui**. Sono già selezionati quelli con clic negli ultimi 28 giorni.

Una **Proprietà di dominio** include un intero dominio e tutti i suoi indirizzi. Un **Prefisso URL** include solo gli indirizzi che iniziano esattamente con quello. Un indirizzo contenuto in un dominio del tuo elenco compare sotto di esso, non selezionato: i suoi accessi sono già conteggiati nei dati del dominio. Selezionalo anche per visualizzarlo separatamente. Ognuno ha i propri dati, quindi non sommarli.

Fallo nell’app di The Machine, sul telefono o sul computer: si avvia da sola appena autorizzi l’accesso. Lo stesso vale per un browser sul computer della tua Machine.

In un altro browser, premi **Apri nell’app di The Machine**: la configurazione continua lì e la pagina che avevi lasciato si apre da sola. Non hai l’app su questo dispositivo? Premi **Scarica l’app** oppure **Incolla un indirizzo invece**: autorizza l’accesso, poi copia l’indirizzo della pagina che non si apre e incollalo nella dashboard.

Hai chiuso la pagina di Google o è passato un po’ di tempo? La configurazione è ancora aperta: premi **Apri di nuovo Google**.

Se compare un messaggio che dice che l’API di Search Console è disattivata nel tuo progetto Google Cloud, premi **Apri Google Cloud**. Accedi con l’account con cui hai creato la tua app Google, premi **Abilita**, attendi un minuto e poi premi **Riprova**. Se in seguito Google termina la sessione, Search Console in **Connessioni** ti chiederà di accedere di nuovo.

## Cambia i siti

Apri Search Console in **Connessioni**, poi **Dettagli**, e premi **Cambia** accanto a **Siti**. Non devi accedere di nuovo. Un sito che deselezioni non riceve nuovi dati, ma quelli già presenti restano. **Riconnetti** serve solo per accedere di nuovo.

## Rimuovila

Nella dashboard: **Connessioni**, apri Search Console, **Dettagli**, poi **Disconnetti**. L’autorizzazione viene rimossa dalla tua Machine. I dati già importati restano.
