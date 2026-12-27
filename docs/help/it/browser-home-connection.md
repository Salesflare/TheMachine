---
title: La connessione di casa del browser
area: troubleshooting
summary: Fai passare il browser della tua Machine ospitata dalla connessione Internet di casa con Tailscale, così i siti accettano i suoi accessi.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Alcuni siti, come LinkedIn, X e quelli che usano una verifica Cloudflare, rifiutano gli accessi da un browser nel cloud. Nella pagina di configurazione puoi far passare il browser della tua Machine ospitata dalla connessione Internet di casa con Tailscale. È gratis, richiede circa 10 minuti e quasi tutto avviene automaticamente.

## Configurazione

1. Nella pagina di configurazione, sotto il browser della tua Machine, seleziona **Tailscale** e premi **Accedi a Tailscale**. Accedi o crea un account gratuito.
2. Installa Tailscale su un computer di casa che resta sempre acceso e accedi con lo stesso account. Non usare un telefono: va in sospensione.
3. Imposta quel computer come nodo di uscita. La pagina di configurazione mostra il menu del suo sistema. Su Linux, esegui `sudo tailscale set --advertise-exit-node`.
4. Premi **Aprilo in Tailscale** e consenti l’operazione: **Impostazioni della Machine**, **Modifica impostazioni di instradamento**, **Usa come nodo di uscita**, **Salva**. Nello stesso menu, seleziona **Disattiva scadenza della chiave**.

La pagina di configurazione spunta automaticamente ogni passaggio. Se hai un solo nodo di uscita, il browser inizierà subito a usarlo. Se ne hai più di uno, scegline uno e premi **Usa questo nodo di uscita**.

## Verifica

Premi **Provala**. La pagina mostra da dove il web vede il tuo browser: la tua città e il tuo provider Internet.

## Quando il computer di casa è spento

Il browser si collega direttamente dalla tua Machine, poi torna a passare dalla rete di casa quando il computer si riaccende. Se hai disconnesso Tailscale, premi **Accedi di nuovo**. Tailscale disconnette i dispositivi dopo 6 mesi, a meno che la scadenza della chiave non sia disattivata. La pagina di configurazione mostra la data.

## Interrompi l’uso

Premi **Smetti di usarla** per tornare a collegarti direttamente. **Disconnetti anche da Tailscale** disconnette da Tailscale anche il browser della tua Machine. La console di amministrazione di Tailscale lo mostrerà come Scaduto, e potrai rimuoverlo da lì.
