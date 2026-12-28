---
title: Administratif
area: graph
summary: Ce que vous avez commandé, ce que vous pouvez encore retourner et jusqu’à quand, les articles sous garantie et tous vos achats, à partir de vos e-mails.
covers: tab:admin
code: machine/admin/page.py, machine/admin/lines.py, machine/admin/late.py, machine/admin/rows.py, machine/admin/papers.py, machine/admin/sieve.py, machine/app/admin.py, dashboard/admin.js
order: 9
translated: 3d5a9fae82eca10d
---
**Administratif** est une fonctionnalité expérimentale. Lorsqu’elle est activée pour votre Machine, elle apparaît dans la barre latérale. Elle reste privée : rien n’est partagé avec une équipe ou une Fleet.

Votre Machine repère les commandes, factures, reçus, colis et garanties dans vos e-mails, puis rassemble les informations correspondantes sur une seule ligne. Vous n’avez rien à remplir.

## Contenu de la page

- **En route** : les colis qui ne sont pas encore arrivés, ceux à récupérer en priorité, avec la date annoncée par le magasin et un lien de suivi lorsqu’il est fourni par le transporteur. Un colis dont personne n’a parlé pendant un mois disparaît de cette liste.
- **Retour possible** : la date limite pour retourner un achat, les dates les plus proches en premier. Lorsqu’un e-mail indique seulement « 30 jours après la livraison », la date est calculée et cela est précisé sur la ligne.
- **Sous garantie** : la date de fin de garantie, avec la garantie et la facture accessibles en un clic.
- **Tous les achats** : les plus récents en premier. Recherchez par article, magasin, numéro de commande ou numéro de série.

Sélectionnez une ligne pour voir les informations disponibles et l’e-mail qui les indique. Vous pouvez aussi ouvrir les fichiers associés depuis cette ligne.

Au début, votre Machine analyse progressivement les e-mails de l’année écoulée, en commençant par les deux derniers mois. Cela prend quelques semaines, et la page indique où elle en est.

## Quand quelque chose ne va pas

Appuyez sur ✕ sur une ligne, ou ouvrez la ligne et appuyez sur **Incorrect**. Dans les trois premières listes, l’achat disparaît uniquement de cette liste. Dans **Tous les achats**, il disparaît entièrement. Il reste masqué, même lorsque de nouveaux e-mails arrivent. **Annuler** le rétablit.

**Pas sûr** indique ce que vous pouvez vérifier vous-même. Ouvrez la ligne :

- Aucun e-mail ne confirme la livraison : indiquez la date limite de retour.
- Vous n’avez reçu qu’une facture, d’un expéditeur qui ne vous a jamais rien envoyé d’autre : appuyez sur **C’est à moi** ou sur **Incorrect**.

Si la devise d’un montant n’est pas clairement indiquée, le symbole figurant dans l’e-mail est conservé, comme $24.00, sauf si les autres commandes passées dans ce magasin ou le pays permettent de déterminer de quel dollar il s’agit.

## Colis en retard

Lorsqu’un colis a au moins trois jours de retard par rapport à la date annoncée par le magasin et que celui-ci ne vous a pas écrit depuis, une tâche vous est proposée pour demander où il est. Elle se ferme automatiquement à l’arrivée du colis ou lorsque le magasin vous écrit.

Une facture n’est jamais indiquée comme payée sans reçu ni autre preuve. Si vous supprimez un e-mail, les informations qui en proviennent sont également supprimées.

Vous pouvez aussi lui poser des questions, par exemple : « Où ai-je acheté mon téléphone et combien m’a-t-il coûté ? »
