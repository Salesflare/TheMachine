---
title: Relances
area: graph
summary: Relancez automatiquement les personnes qui ne répondent pas, pour tout un tableau ou un projet. Une confirmation est demandée, sauf indication contraire.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 54474860b53a97dc
---
Quand une personne sur un tableau cesse de répondre, votre Machine rédige une relance à votre place, dans votre style et dans la même conversation. Cette option est désactivée tant que vous ne l’activez pas. Si une de vos compétences correspond au tableau, les brouillons la suivent, y compris pour l’ordre des éléments dans l’e-mail.

## Activer les relances

Sur un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Le paramètre s’applique à tous les projets du tableau. Vous pouvez aussi appuyer sur **Relances désactivées** sous le nom du tableau, ou sur **Les relancer** dans une étape qui contient des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯**, sur le tableau ou sur sa page. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le paramètre du tableau. Le paramètre du projet prévaut sur celui du tableau.

## Paramètres

- Par défaut, la relance attend de 3 à 7 jours sans réponse. Elle est rédigée après le délai le plus court et envoyée au plus tard à la fin du délai le plus long, même si votre utilisation est limitée.
- **Seulement les jours de travail** : aucun brouillon n’est rédigé ni envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues ces jours-là attendent le prochain matin de travail. Activé pour Travail, désactivé pour Personnel.
- Par défaut, 1 à 3 relances sont prévues. Le nombre minimum est toujours envoyé et les autres sont rédigées en brouillon. Si votre Machine pense qu’il vaut mieux s’arrêter, le brouillon en explique la raison (« The Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou choisir **Arrêter les relances ici**. Le nombre maximal de relances ne sera jamais dépassé.
- **Étapes** : par défaut, **Toutes les étapes ouvertes**, à l’exception de la dernière étape du tableau et de l’étape « Au point mort ou refusé ». **Personnaliser** permet d’activer ou de désactiver des étapes et de définir un délai particulier pour chacune.
- **Canaux** : les canaux connectés qui permettent l’envoi. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** permet d’essayer le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : activé si le tableau contient cette étape.

## Demander une confirmation ou envoyer automatiquement

Par défaut, l’option **Me demander avant d’envoyer** est activée : les brouillons attendent dans vos tâches. **Envoyer sans demander** vaut autorisation permanente pour ce tableau ou ce projet, pour les e-mails adressés aux personnes qui participent déjà à la conversation. Tout cas inhabituel ou tout échec, ainsi que tout message adressé à une nouvelle personne, attend tout de même votre confirmation. Le niveau Prudent demande toujours une confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail. Leurs brouillons attendent dans votre liste et dans le récap du matin.

Si une tâche est déjà en attente de leur réponse dans cette conversation, sous **En attente des autres**, la relance est intégrée à cette tâche. Elle réapparaît à l’heure prévue pour la relance, avec **Écrivez une courte relance**, au lieu de créer une deuxième tâche.

Juste avant l’envoi, la conversation est vérifiée à nouveau. Si quelqu’un a écrit depuis la création du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche le message, son auteur et la date d’envoi, avec **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, et non dans une tâche par e-mail. Pendant la rédaction des brouillons, la tâche indique « Rédaction de 3 relances… », puis « 8 relances prêtes pour Alpha testers ».

**Vérifier** les affiche les unes sous les autres, chacune en entier, pour que vous puissiez toutes les lire en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance sélectionnée. Au clavier, j et k (ou les flèches) permettent de passer d’une relance à l’autre. Entrée l’envoie, e la modifie, s l’ignore (appuyez à nouveau pour annuler), x la coche ou la décoche, et c permet de demander des modifications. **Envoyer toutes les relances cochées** envoie celles qui sont encore cochées.

Chaque relance est accompagnée de son brouillon. Si une relance ne peut pas être rédigée, le message indique ce qui manque (« Aucun brouillon. Il faut d’abord savoir à qui l’envoyer. ») et elle n’est pas cochée. **Rédiger** demande tout de même de créer le brouillon. Si plusieurs destinataires sont possibles, le message indique « Destinataire : à choisir lors de l’envoi », et **Envoyer** vous demande de faire votre choix.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, avec la mention « Ignorée » et l’option **Annuler**. La relance est ignorée définitivement quand vous fermez la vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer**, dans les relances du projet ou dans la tâche correspondante sous **Fait**, tant qu’aucune relance plus récente n’a été envoyée. La relance d’un seul projet est une tâche classique.

**Demander des modifications…** réécrit tous les brouillons cochés, ou seulement celui sélectionné, selon vos instructions. Rien n’est envoyé et **Annuler la modification** restaure le texte précédent. Tant que la zone de saisie est ouverte ou qu’une réécriture est en cours, aucun envoi n’est possible. Tout brouillon modifié s’affiche à nouveau avant de pouvoir être envoyé.

Si plusieurs relances sont envoyées à la suite, y compris avec l’option Envoyer sans demander, chaque boîte aux lettres en envoie une toutes les 30 à 45 secondes. La tâche indique la progression : « Envoi de 3 sur 8… ». **Arrêter l’envoi** interrompt les envois suivants. Celui qui est déjà en cours est envoyé, et les autres retournent dans la vérification sous forme de brouillons à envoyer plus tard (« Envoi arrêté. 1 envoyé, 11 conservés en brouillon. »).

## E-mails envoyés avant que votre Machine ne les lise

Les e-mails que vous avez envoyés depuis une autre application avant que votre Machine ne lise cette boîte aux lettres sont également pris en compte. Elle lit la conversation elle-même ou, si elle ne le peut pas, les anciens e-mails cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent comme trois, et le délai « Sans réponse depuis » commence au premier e-mail. Si le nombre maximal de relances est déjà atteint, elle n’en rédige pas d’autre.

## Quand les relances s’arrêtent

Les relances s’arrêtent quand la personne répond, quand le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, et quand vous mettez une relance en attente ou l’ignorez. Avant de rédiger une relance, votre Machine vérifie la conversation pour repérer tout nouveau message et éviter de relancer quelqu’un qui a déjà répondu ailleurs.

Une relance est également clôturée dès que quelqu’un écrit à nouveau dans la même conversation. Les relances d’un autre projet ne sont jamais prises en compte. Si votre Machine estime qu’une relance est inutile pour une autre raison, la tâche reste ouverte et en indique la raison. C’est à vous de décider.

**Mettre en pause**, dans **Relances…**, suspend les relances d’un tableau ou d’un projet sans les désactiver. Aucun brouillon n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez une date de reprise ou appuyez sur **Reprendre** quand vous êtes prêt. Le délai reprend là où il en était et les relances échues arrivent une par une. Le statut **En pause** s’affiche entre-temps.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à l’étape « Au point mort ou refusé » si cette option est activée. Si les relances sont arrêtées avant tout envoi, le projet affiche « Relances arrêtées » et reste dans son étape.

Si l’e-mail a été rejeté et que la personne a une autre adresse, la relance est envoyée à cette adresse (« Adresse rejetée, nouvelle adresse : <address> »). Si l’adresse d’un brouillon est rejetée avant son envoi, celui-ci est suspendu : « Non envoyé : l’adresse <address> a été rejetée ». Il est redirigé vers l’autre adresse de la personne et attend que vous appuyiez sur Envoyer.

Si la personne n’a pas d’autre adresse, les relances passent sur LinkedIn ou WhatsApp si ces canaux sont autorisés et que vous y échangez avec elle. Sinon, elles s’arrêtent avec le message « E-mail rejeté ». Si le projet est important, une tâche vous demande de trouver une nouvelle adresse.

## Où voir les relances

L’en-tête du tableau indique « Relances activées, prochaine : jeu. ». Un projet du tableau affiche la prochaine relance ou signale qu’une relance est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances attendent si votre Machine est occupée ou approche de sa limite d’utilisation, puis reprennent plus tard. Avec l’IA incluse, elles partagent l’espace mensuel consacré aux brouillons avec les tâches préparées à l’avance, sans jamais l’épuiser. Sur un tableau partagé, seule la Machine de la personne propriétaire du projet effectue les relances.
