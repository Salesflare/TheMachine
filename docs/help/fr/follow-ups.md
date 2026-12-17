---
title: Relances
area: graph
summary: Relancez automatiquement les personnes qui ne répondent pas, pour tout un tableau ou un projet. Une confirmation est demandée, sauf indication contraire de votre part.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: e4be28a7bb2239eb
---
Quand une personne sur un tableau ne répond plus, votre Machine rédige la relance à votre place, avec votre ton et dans la même conversation. Cette option est désactivée jusqu’à ce que vous l’activiez. Si une de vos compétences s’applique au tableau, les brouillons la suivent, y compris pour l’ordre des éléments dans l’e-mail.

## Activer les relances

Dans un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Cela concerne tous les projets du tableau. Vous pouvez aussi sélectionner **Relances désactivées** sous le nom du tableau, ou **Les relancer** dans une étape contenant des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯**, sur le tableau ou sur sa page. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le paramètre du tableau. Le paramètre du projet l’emporte sur celui du tableau.

## Paramètres

- Par défaut, attendez de 3 à 7 jours sans réponse. Une relance est rédigée après le délai le plus court et envoyée au plus tard à la fin du délai le plus long, même si votre utilisation est presque à sa limite.
- **Seulement les jours de travail** : rien n’est rédigé ni envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues ces jours-là attendent le prochain matin travaillé. Cette option est activée pour Fleet Travail et désactivée pour Fleet Famille.
- Par défaut, effectuez de 1 à 3 relances. Le nombre minimal est toujours envoyé, les autres sont rédigées. Si votre Machine pense qu’il vaut mieux s’arrêter, le brouillon en indique la raison (« Votre Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou choisir **Arrêter les relances ici**. Le nombre maximal ne sera jamais dépassé.
- **Étapes** : **Toutes les étapes ouvertes**, c’est-à-dire pas la dernière étape du tableau, ni « Au point mort ou refusé ». **Personnaliser** vous permet d’activer ou de désactiver des étapes et de définir un délai propre à chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** essaie le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : cette option est activée si le tableau comporte cette ligne.

## Demander confirmation ou envoyer automatiquement

Par défaut, l’option **Me demander avant d’envoyer** est activée : les brouillons restent dans vos tâches. **Envoyer sans demander** autorise l’envoi automatique pour le tableau ou le projet concerné, pour les e-mails adressés aux personnes déjà présentes dans la conversation. Tout cas inhabituel ou échec, ainsi que tout message adressé à une nouvelle personne, attend toujours votre confirmation. Le niveau de prudence demande toujours une confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail. Leurs brouillons restent dans votre liste et dans le récap du matin.

Si une tâche attend déjà une réponse de ces personnes dans cette conversation, sous **En attente des autres**, la relance est associée à cette tâche. Elle réapparaît au moment prévu pour la relance, avec **Écrivez une courte relance**, plutôt que de créer une deuxième tâche.

Juste avant l’envoi, la conversation est vérifiée une nouvelle fois. Si quelqu’un a écrit depuis la création du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche le message, son auteur et la date, ainsi que **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, et non dans une tâche par e-mail. Pendant la rédaction, le message indique « Rédaction de 3 relances… », puis « 8 relances prêtes pour les testeurs Alpha ».

**Vérifier** affiche les relances les unes sous les autres, en entier, pour que vous puissiez toutes les lire en faisant défiler la page. Les options **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance sélectionnée. Au clavier, j et k (ou les touches fléchées) permettent de passer d’une relance à l’autre. Entrée l’envoie, e la modifie, s l’ignore (et annule de nouveau cette action), x la coche ou la décoche, et c permet d’y apporter des modifications. **Envoyer tous les éléments cochés** envoie ceux qui sont encore cochés.

Chaque relance comprend son brouillon. Lorsqu’il est impossible d’en rédiger un, le message indique ce qu’il faut d’abord (« Aucun brouillon. Il faut d’abord savoir à qui l’envoyer. ») et la relance n’est pas cochée. **Rédiger** permet de demander quand même le brouillon. Si un brouillon peut être envoyé à plusieurs destinataires, le message indique « Destinataire : à choisir au moment de l’envoi », et **Envoyer** vous demande de faire un choix.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, avec la mention « Ignoré » et l’option **Annuler**. Il est ignoré définitivement à la fermeture de la vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer**, dans les relances du projet ou dans sa tâche sous « Fait », à condition qu’aucune relance plus récente ne soit arrivée. La relance d’un seul projet est une tâche standard.

**Demander des modifications…** réécrit tous les brouillons cochés ou seulement celui sélectionné, selon vos instructions. Rien n’est envoyé et **Annuler la modification** restaure l’ancien texte. Tant que le champ est ouvert ou qu’une réécriture est en cours, aucun envoi n’est possible. Tout brouillon modifié s’affiche de nouveau avant son envoi.

Lorsque plusieurs relances sont envoyées à la suite, y compris avec l’option « Envoyer sans demander », chaque boîte mail en envoie une toutes les 30 à 45 secondes. La tâche indique l’avancement : « Envoi de 3 sur 8… ». **Arrêter l’envoi** interrompt les envois suivants. Celui déjà en cours est envoyé, et les autres redeviennent des brouillons dans la vérification, à envoyer plus tard (« Envoi interrompu. 1 envoyé, 11 conservés comme brouillons. »).

## E-mails envoyés avant que votre Machine ne les lise

Les e-mails que vous avez envoyés depuis une autre application avant que votre Machine ne lise cette boîte mail sont également pris en compte. Elle lit la conversation elle-même ou, si ce n’est pas possible, les e-mails précédents cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent pour trois, et le délai « Sans réponse depuis » part du premier. Si vous avez déjà atteint le nombre maximal de relances, aucun autre brouillon n’est créé.

## Quand les relances s’arrêtent

Les relances s’arrêtent en cas de réponse, lorsque le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, ainsi que lorsque vous mettez une relance en attente ou l’ignorez. Avant de rédiger un message, votre Machine vérifie la conversation pour repérer tout nouveau message et éviter de relancer quelqu’un qui a déjà répondu ailleurs.

Une relance est également clôturée si quelqu’un a déjà écrit de nouveau dans cette même conversation. Les relances d’un autre projet ne sont jamais prises en compte. Si votre Machine estime qu’une relance n’est pas nécessaire pour une autre raison, la tâche reste ouverte et en indique la raison. C’est à vous de décider.

**Mettre en pause**, dans **Relances…**, suspend les relances d’un tableau ou d’un projet sans les désactiver. Rien n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez une date de reprise ou sélectionnez **Reprendre** quand vous êtes prêt. Le délai reprend là où il s’était arrêté et les relances échues sont traitées une par une. Le statut **En pause** s’affiche entre-temps.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à « Au point mort ou refusé » si cette option est activée. Si les relances sont arrêtées avant tout envoi, le message « Relances arrêtées » s’affiche et le projet reste dans son étape.

Si l’e-mail a été rejeté et que la personne a une autre adresse, la relance est envoyée à cette adresse (« Adresse rejetée, nouvelle adresse : <address> »). Si l’adresse d’un brouillon est rejetée avant son envoi, celui-ci est mis en attente : « Non envoyé : adresse <address> rejetée ». Il est déplacé vers l’autre adresse de la personne et attend que vous l’envoyiez.

Un nouvel envoi peut également indiquer quelle adresse utiliser. Si, depuis la même boîte mail et au cours des sept derniers jours, vous avez envoyé le même objet et le même texte à une seule autre adresse, et que les deux e-mails sont dans la relance, celle-ci utilise la conversation du nouvel envoi. Si une relance attendait que vous choisissiez une adresse, le brouillon est de nouveau préparé dès que l’adresse est connue.

S’il n’y a pas d’autre adresse, les relances passent sur LinkedIn ou WhatsApp si ce canal est autorisé et que vous y échangez avec la personne. Sinon, elles s’arrêtent avec le message « E-mail rejeté ». Si le projet est important, une tâche vous demande de trouver une nouvelle adresse.

## Où les voir

L’en-tête du tableau indique « Relances activées, prochaine : jeu. ». Un projet du tableau affiche sa prochaine relance, ou indique qu’elle est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances attendent si votre Machine est occupée ou approche de sa limite d’utilisation, puis rattrapent leur retard. Avec l’IA incluse, elles partagent l’espace mensuel réservé aux brouillons avec les tâches préparées à l’avance, sans jamais l’épuiser. Sur un tableau partagé, seule la Machine de la personne propriétaire du projet effectue les relances.
