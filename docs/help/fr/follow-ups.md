---
title: Relances
area: graph
summary: Relancez automatiquement en cas d’absence de réponse, pour tout un tableau ou un seul projet. Une confirmation est demandée avant l’envoi, sauf indication contraire.
covers: follow-ups
code: follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 588cb29f51047e73
---
Quand une personne sur un tableau ne répond plus, votre Machine rédige une relance à votre place, avec votre ton et dans la même conversation. Les relances sont désactivées jusqu’à ce que vous les activiez. Quand une de vos compétences correspond au tableau, les brouillons la suivent, y compris pour l’ordre des éléments dans l’e-mail.

## Activer les relances

Sur un tableau, sélectionnez **⋯**, puis **Relances…**, et cochez **Relancer sans réponse**. Cela concerne tous les projets de ce tableau. Vous pouvez aussi appuyer sur **Relances désactivées** sous le nom du tableau, ou sur **Les relancer** dans une étape qui contient des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, sélectionnez **Relances…** dans son menu **⋯** sur le tableau ou sur sa page. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le paramètre du tableau. Le paramètre du projet l’emporte sur celui du tableau.

## Paramètres

- Par défaut, attendez 3 à 7 jours sans réponse. Une relance est rédigée après le délai le plus court et envoyée au terme du délai le plus long, même si votre quota d’utilisation est presque atteint.
- **Seulement les jours de travail** : aucun brouillon n’est rédigé et aucun message n’est envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**). Les relances prévues ces jours-là attendent le prochain matin de travail. Activé pour Travail, désactivé pour Personnel.
- Par défaut, envoyez 1 à 3 relances. Le nombre minimal est toujours envoyé, et les autres sont proposées en brouillon. Quand votre Machine estime qu’il vaut mieux s’arrêter, le brouillon en indique la raison (« The Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou choisir **Arrêter les relances ici**. Le nombre maximal ne sera jamais dépassé.
- **Étapes** : **Toutes les étapes ouvertes**, sauf la dernière étape du tableau et « Au point mort ou refusé ». **Personnaliser** vous permet d’activer ou de désactiver des étapes et de définir un délai propre à chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** permet d’essayer le canal autorisé suivant.
- **Déplacer vers « Au point mort ou refusé » après la dernière** : activé si le tableau comporte cette ligne.

## Demander confirmation ou envoyer automatiquement

**Me demander avant d’envoyer** est le paramètre par défaut : les brouillons attendent dans vos tâches. **Envoyer sans demander** donne une autorisation permanente pour ce tableau ou ce projet, pour les e-mails destinés aux personnes déjà présentes dans la conversation. Tout cas inhabituel ou échec, ainsi que tout message adressé à une nouvelle personne, attend toujours votre confirmation. Le niveau de prudence demande toujours confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail : leurs brouillons attendent dans votre liste et dans le récap du matin.

Juste avant l’envoi, la conversation est vérifiée à nouveau. Si quelqu’un a écrit depuis la rédaction du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche affiche le message, son auteur et sa date, avec **La lire** et **Refaire pour ce message**, qui demande un nouveau brouillon tenant compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, jamais dans une tâche par e-mail. Pendant la rédaction, le statut indique « Rédaction de 3 relances… », puis « 8 relances prêtes pour les testeurs Alpha ».

**Vérifier** les affiche les unes sous les autres, en entier, pour pouvoir toutes les lire en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance en cours. Au clavier, j et k (ou les flèches) permettent de passer d’une relance à l’autre, Entrée permet d’envoyer, e de modifier, s d’ignorer (et d’annuler l’ignorance), x de cocher ou décocher, et c de modifier. **Tout envoyer** envoie les relances qui sont encore cochées.

Chaque relance est accompagnée de son brouillon. Si une relance ne peut pas être rédigée, un message indique d’abord ce qui manque (« Aucun brouillon. Information requise : le destinataire. ») et la relance n’est pas cochée. **Rédiger** permet quand même de demander le brouillon. Si plusieurs destinataires sont possibles, le message indique « Destinataire : à choisir lors de l’envoi » et **Envoyer** vous demande de faire un choix.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, où il est marqué comme ignoré et accompagné de **Annuler**. Il est ignoré définitivement à la fermeture de la vérification. Vous pouvez rétablir une relance ignorée avec **Récupérer** dans les relances du projet ou dans sa tâche, sous **Fait**, tant qu’aucune relance plus récente n’a été envoyée. La relance d’un seul projet est une tâche ordinaire.

**Demander des modifications…** réécrit tous les brouillons cochés, ou seulement celui en cours, selon vos instructions. Rien n’est envoyé et **Annuler la modification** restaure l’ancien texte. Tant que la zone de saisie est ouverte ou que la réécriture est en cours, rien ne peut être envoyé. Tout brouillon modifié s’affiche à nouveau avant de pouvoir être envoyé.

Quand plusieurs relances sont envoyées à la suite, y compris avec **Envoyer sans demander**, chaque boîte mail en envoie une toutes les 30 à 45 secondes. La tâche indique la progression : « Envoi de 3 sur 8… ». **Arrêter l’envoi** arrête les suivantes : celle qui est déjà en cours d’envoi part quand même, et les autres sont remises en brouillon dans la vérification pour être envoyées plus tard (« Envoi arrêté. 1 envoyée, 11 conservées en brouillon. »).

## E-mails envoyés avant que votre Machine ne les lise

Les e-mails envoyés depuis une autre application, avant que votre Machine ne lise cette boîte mail, sont également pris en compte. Elle lit la conversation elle-même, ou, si elle ne le peut pas, les anciens e-mails cités dans votre dernier message. Ainsi, trois e-mails sans réponse comptent comme trois, et le délai « Sans réponse depuis » commence au premier. Si vous avez déjà atteint le maximum, aucun autre brouillon n’est rédigé.

## Quand les relances s’arrêtent

Les relances s’arrêtent en cas de réponse, quand le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, et quand vous mettez une relance en attente ou l’ignorez. Avant de rédiger, votre Machine vérifie si la conversation contient un nouveau message, pour ne pas relancer quelqu’un qui a déjà répondu ailleurs.

Une relance est également clôturée si quelqu’un a déjà répondu dans cette même conversation. Les relances d’un autre projet ne sont jamais prises en compte. Si votre Machine estime qu’une relance est inutile pour une autre raison, la tâche reste ouverte et en indique la raison : c’est à vous de décider.

**Mettre en pause** dans **Relances…** suspend les relances d’un tableau ou d’un projet sans les désactiver : aucun brouillon n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes le restent. Choisissez la date de reprise ou appuyez sur **Reprendre** quand vous le souhaitez. Le délai reprend là où il en était, et les relances arrivées à échéance sont envoyées une par une. Le statut **En pause** s’affiche entre-temps.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à « Au point mort ou refusé » si cette option est activée. Si les relances sont arrêtées avant tout envoi, il affiche « Relances arrêtées » et reste à la même étape.

Si l’e-mail a été renvoyé et que la personne a une autre adresse, la relance y est envoyée (« Adresse invalide, nouvel envoi à <address> »). Si l’adresse d’un brouillon est invalidée avant son envoi, celui-ci est suspendu : « Non envoyé : l’adresse <address> est invalide », puis il est dirigé vers l’autre adresse de la personne et attend que vous l’envoyiez.

S’il n’y a pas d’autre adresse, les relances passent à LinkedIn ou WhatsApp si ces canaux sont autorisés et que vous y échangez avec la personne. Sinon, elles s’arrêtent avec le message « E-mail renvoyé ». Si le projet est important, une tâche vous demande de trouver une nouvelle adresse.

## Où les voir

L’en-tête du tableau indique « Relances activées, prochaine relance jeu. ». Un projet du tableau affiche sa prochaine relance ou indique qu’elle est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances attendent si votre Machine est occupée ou approche de sa limite d’utilisation, puis reprennent plus tard. Avec l’IA incluse, elles partagent le quota mensuel de brouillons avec les tâches préparées à l’avance, sans jamais l’épuiser. Dans un tableau partagé, seule la Machine de la personne propriétaire du projet envoie des relances.
