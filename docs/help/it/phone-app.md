---
title: Installa l’app e attiva le notifiche
area: getting-started
summary: Installa The Machine sul telefono o sul computer per ricevere una notifica per ogni attività. Telegram è facoltativo.
covers: phone-app
code: manifest.webmanifest, sw.js, dashboard.html
order: 3
translated: 0d3f06ae64fccf77
---
Installa The Machine come app sul telefono o sul computer per ricevere una notifica per ogni attività, risultato e promemoria, durante il tuo [orario di lavoro](work-hours.md). Scegli cosa ricevere in [Notifiche](notifications.md).

L’attività **Sfrutta al meglio The Machine**, in cima ad Attività, include una voce per ogni operazione: **Scarica l’app per il telefono** (vedi [L’app per dispositivi mobili](mobile-app.md)), **Scarica l’app desktop** (vedi [L’app desktop](desktop-app.md)), **Attiva le notifiche** e **Installa su questo computer**. Vengono mostrate solo le opzioni che mancano su quel dispositivo. Tocca × su una voce per chiuderla. Le stesse opzioni sono disponibili in **Impostazioni**, **Generale**, **Questo dispositivo**.

**Installa su questo computer** viene mostrato solo sui computer senza l’app desktop, per esempio un Chromebook.

Nell’app per il telefono, quando le notifiche sono disattivate, compare **Ricevi una notifica quando c’è qualcosa che richiede il tuo intervento.** Tocca **Attiva** per inviare la richiesta al telefono o aprire le sue impostazioni. Tocca **×** per nascondere il messaggio per 7 giorni.

L’app per il telefono non invia mai la richiesta al telefono da sola. Quando hai le prime attività, compare una breve nota, **Non perderti ciò che richiede il tuo intervento**, con le opzioni **Attiva** e **Non ora**. Se scegli **Non ora**, la nota ricompare dopo 1 giorno, poi dopo 3 giorni e infine dopo una settimana, per un massimo di 5 volte. Se hai già rifiutato la richiesta sul telefono, l’app propone solo **Apri impostazioni**.

## Su un computer (Chrome o Edge)

1. Apri il tuo dashboard e fai clic su **Installa l’app** in Impostazioni, **Generale**, **Questo dispositivo**, oppure su **Installa** nella relativa attività su un Chromebook.
2. The Machine si apre in una finestra dedicata. Aggiungila alla barra delle applicazioni o al Dock.
3. Fai clic su **Attiva** accanto alla relativa voce e consenti le notifiche. Riceverai subito una notifica di prova.

## Su Mac (Safari)

1. Nella barra dei menu di Safari, scegli File, poi Aggiungi al Dock.
2. Apri The Machine dal Dock e fai clic su **Attiva**.

## In Firefox

Firefox non può installare l’app. Le notifiche funzionano nella scheda: fai clic su **Attiva** accanto alla relativa voce oppure sulla campanella accanto a **Notifiche** nelle Impostazioni.

## Su iPhone o iPad

1. Apri il tuo dashboard in Safari. Serve iOS 16.4 o versione successiva.
2. Tocca Condividi, poi Aggiungi a schermata Home.
3. Apri The Machine dalla schermata Home e tocca **Attiva**.

Le notifiche funzionano solo nell’app aperta dalla schermata Home, non in una scheda di Safari.

## Su Android

1. Apri il tuo dashboard in Chrome, apri il menu e tocca Installa app.
2. Apri l’app dalla schermata Home e tocca **Attiva**.

## Controlla o modifica le impostazioni

In **Impostazioni**, **Generale**, **Questo dispositivo**, la campanella accanto a **Notifiche** le attiva o disattiva solo su quel dispositivo. **Invia una prova** invia una notifica al dispositivo.

Notifiche bloccate? Sul computer, fai clic sull’icona a sinistra dell’indirizzo e consenti le notifiche. Su iPhone, apri l’app Impostazioni, poi Notifiche e The Machine.

## Apertura rapida

L’app si apre subito mostrando le attività più recenti, poi le aggiorna. Una copia resta sul dispositivo, in forma cifrata, per un massimo di 7 giorni. Viene eliminata quando esci dall’account.

## Offline e Wi-Fi instabile

In aereo o in treno, il dashboard continua a funzionare. Una barra in alto mostra **Offline** e l’ora dell’ultimo aggiornamento. Le tue attività, le chat associate, il Calendario e gli elenchi di Graph si aprono dal dispositivo.

- **Posticipa**, **Non serve**, **Segna come fatto**, **Riapri** e i messaggi in chat a The Machine restano in attesa sul dispositivo. Puoi annullarli con **Annulla**. Vengono inviati automaticamente quando torni online.
- I messaggi alle altre persone non restano in attesa: inviali di nuovo quando torni online.
- Quello che scrivi in una chat resta sul dispositivo finché non lo invii, anche se ricarichi la pagina.
- L’app continua a riprovare da sola. **Prova ora** avvia subito un nuovo tentativo.
- Per collegarti alla tua Machine, serve Tailscale. Un telefono può disattivare Tailscale in background. Se non riesci a collegarti alla tua Machine, la barra mostra **Tailscale potrebbe essere disattivato su questo dispositivo**. Sul telefono, **Apri Tailscale** apre l’app o la sua pagina nello store, così puoi riattivarlo.
- Una Machine occupata può impiegare un po’ a rispondere. In tal caso, l’app mostra **La tua Machine risponde lentamente** e mantiene ciò che vedi. Non significa che sei offline.

## Altri dispositivi

Accedi da ogni dispositivo allo stesso modo. Su una Machine ospitata, una passkey per ogni dispositivo rende più rapido l’accesso: in **Impostazioni** › **Account**, tocca **Gestisci** accanto ad Accesso. Lì puoi anche rinominare o rimuovere una passkey, uscire dall’app su un dispositivo e rimuovere un telefono che riceve notifiche.

Per leggere le notifiche del tuo telefono Android come fonte, consulta [Notifiche Android](android.md).
