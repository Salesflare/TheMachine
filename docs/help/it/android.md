---
title: Notifiche Android
area: connections
summary: Le notifiche del tuo telefono Android, tramite l’app OpenClaw. L’app legge soltanto.
covers: connector:android
code: onboarding.py, android-notifications.mjs
site: Show a setup code, Approve, Remove
translated: daab521544125e31
---
## Cosa legge

Le notifiche del tuo telefono Android, tramite l’app OpenClaw. I codici monouso non vengono inclusi, così come le notifiche di WhatsApp, Telegram, Signal e Discord.

## Cosa può fare

Non può fare nulla sul tuo telefono. Legge soltanto le notifiche.

## Collegala

Su una Machine ospitata:

1. Installa OpenClaw da Google Play sul tuo telefono.
2. Nella dashboard, apri **Connessioni**, poi **Altro**, seleziona le notifiche Android e premi **Mostra un codice di configurazione**.
3. Nell’app OpenClaw, aggiungi un Gateway e scansiona il codice. Poi torna alla dashboard e premi **Approva**.
4. Quando l’app te lo chiede, consenti l’accesso alle notifiche. Poi attiva **Inoltra eventi di notifica** nelle impostazioni dell’app, così le notifiche arrivano appena vengono ricevute e non solo durante il controllo ogni 10 minuti.

Sul tuo computer, associa il telefono nell’app OpenClaw, poi esegui `assistant connect android`.

## Telefono non connesso

Apri l’app OpenClaw sul telefono, poi riprova.

Prima devi associare un nuovo telefono:

- Su una Machine ospitata: premi **Mostra un codice di configurazione** e scansiona il codice nell’app OpenClaw, come descritto in Collegala.
- Sul tuo computer: esegui `openclaw qr` in un terminale, poi scansiona il codice nell’app OpenClaw.

## Rimuovila

- Nella dashboard: apri **Connessioni**, seleziona Android, poi **Dettagli** e infine **Disconnetti**.
- Su una Machine ospitata puoi anche premere **Rimuovi** accanto alla connessione nella pagina di configurazione.

## Rimuovila dal telefono

Disattiva l’accesso alle notifiche per l’app OpenClaw nelle impostazioni di Android, oppure dissocia il telefono nell’app OpenClaw.
