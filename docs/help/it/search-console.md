---
title: Google Search Console
area: connections
summary: Scopri come vanno i tuoi siti nella Ricerca Google con Google Search Console. Può solo leggere i dati.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py
site: Connect, Remove
translated: 3ff6a905d09eff8b
---
## Dati che legge

Per ogni sito che segui: clic, impressioni, percentuale di clic e posizione media giornalieri. Al momento della connessione legge gli ultimi 30 giorni, poi aggiunge ogni nuovo giorno. Google impiega due o tre giorni per consolidare i dati di una giornata, quindi i numeri più recenti risalgono a qualche giorno fa.

Ogni nuovo giorno aggiorna anche una panoramica degli ultimi 28 giorni: il confronto con i 28 giorni precedenti, le principali ricerche e pagine e quelle che hanno guadagnato o perso chiaramente clic. Google esclude le ricerche poco frequenti, quindi la somma dei clic sulle ricerche è inferiore al totale.

Puoi chiedere informazioni su questi numeri in chat o trovarli in Cerca. Non diventano mai attività.

## Cosa può fare

Niente in Search Console. Può solo leggere i dati e non modifica mai i tuoi siti, le sitemap o gli utenti.

## Autorizzazioni richieste

L’autorizzazione a visualizzare i dati di Search Console nell’account Google che scegli. L’accesso è indipendente: le funzionalità già collegate con quell’account, come la posta e il calendario, restano invariate.

Puoi usarla su una Machine installata sul tuo computer, dopo aver collegato Gmail o Google Calendar con la tua app Google. Per ora non è disponibile sulle Machine ospitate da noi.

## Collegarla

1. Nella dashboard: **Connessioni**, **Statistiche**, Google Search Console. Sul tuo computer, `assistant connect search_console` fa la stessa cosa.
2. Lascia selezionato **Lavoro** (oppure scegli **Personale**) e premi **Collega**.
3. Scegli l’account Google che usi per aprire Search Console e autorizza l’accesso nella pagina di Google.
4. Scegli i tuoi siti. Se Search Console mostra un intero dominio, i suoi singoli indirizzi ne fanno parte e non vengono elencati.

Se compare un messaggio che dice che l’API di Search Console è disattivata nel tuo progetto Google Cloud, premi **Apri Google Cloud**. Accedi con l’account con cui hai creato la tua app Google, premi **Abilita**, attendi un minuto e poi premi **Riprova**. Se in seguito Google termina la sessione, Search Console in **Connessioni** ti chiederà di accedere di nuovo.

Per seguire altri siti, apri Search Console in **Connessioni**, vai su **Dettagli** e premi **Riconnetti**.

## Rimuoverla

Nella dashboard: apri Search Console in **Connessioni**, vai su **Dettagli** e premi **Disconnetti**. La sessione viene rimossa dalla tua Machine. I dati già importati restano.
