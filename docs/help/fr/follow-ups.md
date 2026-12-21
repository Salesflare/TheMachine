---
title: Relances
area: graph
summary: Relancez automatiquement une personne qui ne répond pas, pour tout un tableau ou un projet. La Machine vous demande d’abord votre accord, sauf indication contraire de votre part.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: ee1c80915ae371ac
---
Quand une personne sur un tableau ne répond plus, votre Machine rédige une relance à votre place, dans votre style et dans la même conversation. Cette option est désactivée jusqu’à ce que vous l’activiez. Si une de vos compétences s’applique au tableau, les brouillons en tiennent compte, notamment pour l’ordre des éléments dans l’e-mail.

## Activer les relances

Dans un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Le réglage s’applique à tous les projets du tableau. Vous pouvez aussi toucher **Relances désactivées** sous le nom du tableau, ou **Les relancer** dans une étape contenant des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯**, sur le tableau ou sur sa page. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le réglage du tableau. Le réglage propre au projet prime sur celui du tableau.

## Paramètres

- Par défaut, la relance attend 3 à 7 jours sans réponse. Elle est rédigée après le délai le plus court et envoyée au terme du délai le plus long, même si votre utilisation est limitée.
- **Seulement les jours de travail** : rien n’est rédigé ni envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues à ce moment-là attendent le prochain matin travaillé. Activé pour Travail, désactivé pour Personnel.
- Par défaut, la personne est relancée de 1 à 3 fois. La première relance est toujours envoyée et les suivantes sont rédigées. Si la La Machine estime qu’il vaut mieux s’arrêter, le brouillon en explique la raison (« La Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou choisir **Arrêter les relances ici**. Le nombre maximal de relances ne sera jamais dépassé.
- **Étapes** : **Toutes les étapes ouvertes**, sauf la dernière étape du tableau et « Au point mort ou refusé ». **Personnaliser** vous permet d’activer ou de désactiver des étapes et de définir un délai propre à chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. La relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** essaie le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : activé si le tableau comporte cette ligne.

## Demander confirmation ou envoyer automatiquement

**Me demander avant d’envoyer** est le réglage par défaut : les brouillons attendent dans vos tâches. **Envoyer sans demander** vaut autorisation permanente pour ce tableau ou ce projet, pour les e-mails adressés aux personnes déjà présentes dans la conversation. Tout cas inhabituel ou tout échec, ainsi que les messages adressés à une nouvelle personne, attend quand même votre accord. Le niveau de prudence demande toujours votre accord. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, par e-mail ou notification push. Leurs brouillons attendent dans votre liste et dans le récap du matin.

Si une tâche de cette conversation attend déjà une réponse de leur part, sous **En attente des autres**, la relance est ajoutée à cette tâche. Elle réapparaît au moment prévu pour la relance, avec **Écrivez une courte relance**, plutôt que de créer une deuxième tâche.

Juste avant l’envoi, la conversation est vérifiée à nouveau. Si quelqu’un a écrit depuis la rédaction du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche ce message, son auteur et la date, avec **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, jamais dans une tâche par e-mail. Pendant leur rédaction, la tâche indique « Rédaction de 3 relances… », puis « 8 relances prêtes pour Alpha testers ».

**Vérifier** les affiche l’une sous l’autre, au complet, pour que vous puissiez toutes les lire en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance en cours. Au clavier, les touches j et k (ou les flèches) permettent de passer d’une relance à l’autre. Entrée l’envoie, e la modifie, s l’ignore (et annule cette action si vous appuyez à nouveau), x la coche ou la décoche, et c permet de la modifier. **Envoyer tous les éléments cochés** envoie ceux qui sont toujours cochés.

Pendant l’envoi, le bouton indique « Envoi… ». Fermer la vérification ne l’interrompt pas : vous verrez toujours « 1 relance en cours d’envoi », ou la raison pour laquelle elle n’a pas été envoyée.

Chaque relance est accompagnée de son brouillon. S’il est impossible d’en rédiger un, le message indique ce qui manque (« Aucun brouillon. Élément nécessaire : le destinataire. ») et la relance n’est pas cochée. **Rédiger** permet quand même de demander un brouillon. Si un brouillon a plusieurs destinataires possibles, le message indique « Destinataire : à choisir lors de l’envoi », et **Envoyer** vous invite à en choisir un.

**Ignorer** décoche le brouillon et le déplace en bas de la liste. Il est marqué comme ignoré et accompagné de **Annuler**. Il est définitivement ignoré lorsque vous fermez la vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer**, dans les relances du projet ou dans sa tâche sous Fait, tant qu’aucune relance plus récente n’a été créée. La relance d’un projet individuel est une tâche normale.

**Demander des modifications…** réécrit tous les brouillons cochés, ou seulement celui en cours, selon vos instructions. Rien n’est envoyé, et **Annuler la modification** rétablit le texte précédent. Tant que la zone de saisie est ouverte ou que la réécriture est en cours, aucun envoi n’est possible. Un brouillon modifié s’affiche à nouveau avant de pouvoir être envoyé.

Si plusieurs relances sont envoyées à la suite, y compris avec l’option Envoyer sans demander, chaque boîte mail en envoie une toutes les 30 à 45 secondes. La tâche indique l’avancement : « Envoi de la relance 3 sur 8… ». **Arrêter l’envoi** interrompt les suivantes. Celle déjà en cours d’envoi part quand même, et les autres redeviennent des brouillons dans la vérification, à envoyer plus tard (« Envoi interrompu. 1 envoyé, 11 conservés comme brouillons. »).

## E-mails envoyés avant que votre Machine ne les lise

Les e-mails envoyés depuis une autre application, avant que votre Machine ne lise cette boîte mail, sont également pris en compte. Elle lit la conversation elle-même ou, si ce n’est pas possible, les e-mails précédents cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent comme trois, et le délai « Sans réponse depuis » est calculé à partir du premier. Si le nombre maximal de relances est déjà atteint, aucun autre brouillon n’est créé.

## Quand les relances s’arrêtent

Les relances s’arrêtent dès qu’une réponse arrive, que le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, ou que vous mettez une relance en attente ou l’ignorez. Avant de rédiger une relance, votre Machine vérifie la conversation pour repérer les nouveaux messages et éviter de relancer quelqu’un qui a déjà répondu ailleurs.

Une relance est aussi clôturée quand quelqu’un a déjà répondu dans la même conversation. Les relances d’un autre projet ne sont jamais prises en compte. Si votre Machine estime qu’une relance n’est pas nécessaire pour une autre raison, la tâche reste ouverte et indique pourquoi. C’est à vous de décider.

**Mettre en pause**, dans **Relances…**, suspend les relances d’un tableau ou d’un projet sans les désactiver. Rien n’est rédigé ni envoyé, aucune série de relances ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez une date de reprise ou touchez **Reprendre** quand vous êtes prêt. Le délai reprend là où il en était, et les relances prévues sont traitées une par une. Le statut **En pause** s’affiche pendant ce temps.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à l’étape « Au point mort ou refusé » si cette option est activée. Si les relances sont interrompues avant tout envoi, il affiche « Relances arrêtées » et reste à son étape actuelle.

Si l’e-mail de la personne n’a pas été remis et qu’elle a une autre adresse, la relance est envoyée à cette adresse (« Échec de remise, nouvelle adresse : <address> »). Si l’adresse d’un brouillon n’est plus valide avant son envoi, celui-ci est retenu : « Non envoyé : l’adresse <address> n’a pas été joignable ». La relance est alors envoyée à son autre adresse et attend que vous l’envoyiez.

Un renvoi peut aussi indiquer quelle adresse utiliser. Si, depuis la même boîte mail, vous avez envoyé le même objet et le même texte à une seule autre adresse dans les sept derniers jours, et que les deux e-mails figurent dans la relance, celle-ci utilise la conversation du renvoi. Si une relance attendait que vous choisissiez une adresse, le brouillon est préparé à nouveau une fois l’adresse confirmée.

Si aucune autre adresse n’est disponible, les relances passent à LinkedIn ou WhatsApp lorsque ces canaux sont autorisés et que vous y échangez avec la personne. Sinon, elles s’arrêtent avec le message « Échec de remise de l’e-mail ». Si le projet est important, une tâche vous invite à trouver une nouvelle adresse.

## Où voir les relances

L’en-tête du tableau indique « Relances activées, prochaine relance : jeu. ». Un projet du tableau affiche la prochaine relance ou indique qu’elle est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances attendent lorsque votre Machine est occupée ou approche de sa limite d’utilisation, puis rattrapent leur retard. Avec l’IA incluse, elles partagent le quota mensuel de rédaction avec les tâches préparées à l’avance, sans jamais l’épuiser. Dans un tableau partagé, seule la Machine de la personne propriétaire du projet effectue les relances.
