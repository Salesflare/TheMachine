---
title: Relances
area: graph
summary: Relancez automatiquement les personnes qui ne répondent pas, pour tout un tableau ou un seul projet. Une confirmation est demandée avant l’envoi, sauf indication contraire de votre part.
covers: follow-ups
code: machine/people/follow_ups.py, assistant.py, dashboard.html
order: 7
translated: 2f0fc5eea5c48263
---
Quand une personne dans un tableau cesse de répondre, votre Machine rédige une relance à votre place, avec votre ton et dans la même conversation. Cette option est désactivée tant que vous ne l’activez pas. Si une de vos compétences correspond au tableau, les brouillons la respectent, y compris pour l’ordre des informations dans l’e-mail.

## Activer les relances

Dans un tableau, appuyez sur **⋯**, puis sur **Relances…**, et cochez **Relancer sans réponse**. Cela concerne tous les projets de ce tableau. Vous pouvez aussi appuyer sur **Relances désactivées** sous le nom du tableau, ou sur **Les relancer** dans une étape qui contient des projets sans réponse depuis au moins 10 jours.

Pour un seul projet, appuyez sur **⋯** dans le tableau ou sur sa page, puis sur **Relances…**. **Pour ce projet** vous permet de choisir **Activé**, **Désactivé** ou le paramètre du tableau. Le paramètre du projet l’emporte sur celui du tableau.

## Paramètres

- Par défaut, attendez 3 à 7 jours sans réponse. Une relance est rédigée après le délai le plus court et envoyée au plus tard après le délai le plus long, même si votre utilisation est limitée.
- **Seulement les jours de travail** : aucun brouillon n’est rédigé ni envoyé pendant vos jours de congé (selon **Paramètres** > **Notifications** > **Heures de travail**), le 1er janvier ou un jour férié indiqué dans un calendrier des jours fériés que vous suivez dans Google Agenda. Les éléments arrivant à échéance ces jours-là attendent le prochain matin de travail. Activée pour Travail, désactivée pour Perso.
- Par défaut, effectuez 1 à 3 relances. Votre Machine envoie toujours le minimum et prépare les suivantes en brouillon. Si votre Machine pense qu’il vaut mieux s’arrêter, le brouillon explique pourquoi (« The Machine s’arrêterait ici : 9 e-mails sans réponse depuis août ») et n’est pas coché. Vous pouvez l’envoyer, l’ignorer ou choisir **Arrêter les relances ici**. Le nombre de relances ne dépasse jamais le maximum.
- **Étapes** : **Toutes les étapes ouvertes** est sélectionné par défaut. La dernière étape du tableau et l’étape « Au point mort ou refusé » sont donc exclues. **Personnaliser** vous permet d’activer ou de désactiver des étapes et de définir un délai différent pour chacune.
- **Canaux** : les canaux connectés qui permettent d’envoyer des messages. Une relance est envoyée sur le même canal que le dernier message. **Changer de canal sans réponse** permet d’essayer le prochain canal autorisé.
- **Déplacer vers « Au point mort ou refusé » après la dernière** est activé si le tableau contient cette ligne.

## Demander une confirmation ou envoyer automatiquement

Par défaut, **Me demander avant d’envoyer** est sélectionné : les brouillons attendent dans vos tâches. **Envoyer sans demander** autorise systématiquement l’envoi pour ce tableau ou ce projet, aux personnes déjà présentes dans la conversation. Tout cas inhabituel ou tout échec, ainsi que les messages adressés à une nouvelle personne, attend toujours votre confirmation. Le niveau Prudent demande toujours une confirmation. Une relance n’est jamais envoyée deux fois.

Les relances ne vous envoient jamais de notification, ni par notification push ni par e-mail. Leurs brouillons vous attendent dans votre liste et dans le récap du matin.

Si une tâche attend déjà une réponse de cette personne dans la conversation, sous **En attente des autres**, la relance est associée à cette tâche. Elle réapparaît au moment prévu pour la relance, avec **Écrivez une courte relance**, au lieu de créer une deuxième tâche.

Juste avant l’envoi, la conversation est vérifiée à nouveau. Si quelqu’un a écrit depuis la création du brouillon, celui-ci n’est pas envoyé : « Non envoyé : nouveau message dans la conversation ». La tâche indique le message, son auteur et la date, avec **La lire** et **Refaire pour ce message**. Cette dernière option demande un nouveau brouillon qui tient compte du message.

## Vérifier les relances

Les relances d’un tableau sont regroupées dans une seule tâche, et non dans une tâche par e-mail. Pendant la rédaction des brouillons, le message « Rédaction de 3 relances… » s’affiche, puis « 8 relances prêtes pour les testeurs Alpha ».

**Vérifier** affiche les relances les unes sous les autres, chacune en entier, pour les parcourir en faisant défiler la page. **Envoyer**, **Modifier** et **Ignorer** s’affichent pour la relance sélectionnée. Au clavier, j et k (ou les flèches) permettent de passer d’une relance à l’autre. Entrée l’envoie, e permet de la modifier, s de l’ignorer (une deuxième fois pour annuler), x de la cocher ou de la décocher, et c de demander des modifications. **Envoyer tout ce qui est coché** envoie celles qui sont encore cochées.

Pendant l’envoi, le bouton affiche « Envoi… ». Fermer la vérification n’interrompt pas l’envoi : le message « 1 relance en cours d’envoi » s’affiche, ou une explication indique pourquoi elle n’a pas été envoyée.

Chaque relance est accompagnée de son brouillon. Si un brouillon ne peut pas être rédigé, le message indique d’abord ce qui manque (« Aucun brouillon. À préciser : le destinataire. ») et la relance n’est pas cochée. **Rédiger** demande quand même la création du brouillon. Si un brouillon a plusieurs destinataires possibles, le message « Destinataire : à choisir au moment de l’envoi » s’affiche, et **Envoyer** vous demande de faire un choix.

**Ignorer** décoche un brouillon et le déplace en bas de la liste, où il est marqué comme ignoré avec l’option **Annuler**. Il est ignoré définitivement à la fermeture de la vérification. Une relance ignorée peut être récupérée avec **Récupérer**, dans les relances du projet ou dans la tâche correspondante sous « Fait », à condition qu’aucune relance plus récente n’ait été envoyée. La relance d’un seul projet est une tâche ordinaire.

**Demander des modifications…** réécrit tous les brouillons cochés, ou seulement celui qui est sélectionné, selon vos indications. Rien n’est envoyé, et **Annuler la modification** rétablit l’ancien texte. Tant que la zone de saisie est ouverte ou que la réécriture est en cours, aucun envoi n’est possible. Tout brouillon modifié s’affiche à nouveau avant son envoi.

Lorsque plusieurs relances sont envoyées à la suite, y compris avec l’option Envoyer sans demander, chaque boîte mail en envoie une toutes les 30 à 45 secondes. La tâche indique l’avancement : « Envoi de 3 sur 8… ». **Arrêter l’envoi** interrompt les suivantes. Celle qui est déjà en cours d’envoi part quand même, et les autres reviennent dans la vérification sous forme de brouillons à envoyer plus tard (« Envoi interrompu. 1 envoyée, 11 conservées en brouillon. »).

## E-mails envoyés avant que votre Machine les lise

Les e-mails que vous avez envoyés depuis une autre application avant que votre Machine lise cette boîte mail sont également pris en compte. Elle lit la conversation elle-même (ou, si elle ne le peut pas, les e-mails précédents cités dans votre dernier message). Ainsi, trois e-mails sans réponse comptent comme trois, et la durée « Sans réponse depuis » est calculée à partir du premier. Si vous avez déjà atteint le maximum, aucun autre brouillon n’est rédigé.

## Quand les relances s’arrêtent

Les relances s’arrêtent quand la personne répond, quand le projet est gagné, perdu, archivé ou déplacé vers une étape fermée, et quand vous mettez une relance en attente ou l’ignorez. Avant de rédiger un brouillon, votre Machine vérifie si la conversation contient un message plus récent, pour ne pas relancer quelqu’un qui a déjà répondu ailleurs.

Une relance se ferme aussi lorsqu’une personne a déjà écrit à nouveau dans cette même conversation. La relance d’un autre projet n’est jamais prise en compte. Si votre Machine pense qu’une relance n’est pas nécessaire pour une autre raison, la tâche reste ouverte et en indique la raison. C’est à vous de décider.

**Mettre en pause**, dans **Relances…**, suspend les relances d’un tableau ou d’un projet sans les désactiver. Aucun brouillon n’est rédigé ni envoyé, aucun cycle ne se termine et les tâches de relance ouvertes restent ouvertes. Choisissez la date de reprise ou appuyez sur **Reprendre** quand vous êtes prêt. Le délai reprend là où il en était, et les relances arrivées à échéance sont envoyées une par une. L’état **En pause** s’affiche entre-temps. Vos autres messages continuent d’être envoyés.

Après la dernière relance sans réponse, le projet affiche « Aucune réponse après 3 relances » et passe à l’étape « Au point mort ou refusé » si cette option est activée. Si les relances sont arrêtées avant tout envoi, le message « Relances arrêtées » s’affiche et le projet reste dans son étape.

Si l’e-mail de la personne a été rejeté et qu’elle a une autre adresse, la relance est envoyée à cette adresse (« Adresse rejetée, envoi à <address> »). Si l’adresse d’un brouillon est rejetée avant son envoi, celui-ci est mis en attente : « Non envoyé : adresse <address> rejetée ». Il est associé à l’autre adresse de la personne et attend que vous l’envoyiez.

Un renvoi peut également indiquer quelle adresse utiliser. Si vous avez envoyé le même objet et le même texte à une seule autre adresse depuis la même boîte mail au cours des sept derniers jours, et que les deux e-mails sont dans la relance, celle-ci utilise la conversation du renvoi. Si vous deviez choisir une adresse pour une relance en attente, le brouillon est préparé à nouveau dès que l’adresse est confirmée.

Si aucune autre adresse n’est disponible, les relances passent sur LinkedIn ou WhatsApp lorsque c’est autorisé et que vous y échangez avec cette personne. Sinon, elles s’arrêtent avec le message « E-mail rejeté ». Si le projet est important, une tâche vous demande de trouver une nouvelle adresse.

## Où voir les relances

L’en-tête du tableau indique « Relances activées, prochaine : jeu. ». Un projet du tableau affiche sa prochaine relance, ou indique qu’une relance est prête. La page du projet répertorie les relances envoyées, y compris celles envoyées automatiquement.

Les relances attendent si votre Machine est occupée ou proche de sa limite d’utilisation, puis rattrapent leur retard. Avec l’IA incluse, elles partagent le quota mensuel de brouillons avec les tâches préparées à l’avance, et ne l’épuisent donc jamais. Dans un tableau partagé, seule la Machine de la personne propriétaire du projet effectue les relances.
