---
title: Google Search Console
area: connections
summary: Suivez les performances de vos sites dans Google Search avec Google Search Console. L’intégration est en lecture seule.
covers: connector:search_console
code: connectors/search_console.py, machine/sources/search_console_setup.py, machine/sources/google_step.py
site: Connect, Remove
translated: a7ca5d96adecf19f
---
## Données consultées

Pour chaque site que vous suivez : les clics, les impressions, le taux de clics et la position moyenne par jour. Les 30 derniers jours au moment de la connexion, puis chaque nouvelle journée. Google met deux ou trois jours à stabiliser les données d’une journée. Les chiffres les plus récents ont donc quelques jours de retard.

Chaque nouvelle journée actualise aussi un aperçu des 28 derniers jours : une comparaison avec les 28 jours précédents, vos principales recherches et pages, ainsi que celles qui ont nettement gagné ou perdu des clics. Google exclut les recherches peu fréquentes, les résultats de recherche totalisent donc moins que le total des clics.

Posez des questions sur ces chiffres dans le chat ou consultez-les dans Search. Ils ne créent jamais de tâches.

## Fonctionnalités

Aucune action dans Search Console. L’intégration est en lecture seule et ne modifie jamais vos sites, vos sitemaps ni vos utilisateurs.

## Autorisations demandées

L’autorisation de consulter les données Search Console du compte Google que vous choisissez. Il s’agit d’une connexion distincte : ce que ce compte utilise déjà ici, comme les e-mails et l’agenda, reste inchangé.

L’intégration fonctionne sur une Machine installée sur votre ordinateur, une fois Gmail ou Google Agenda connecté avec votre propre application Google. Elle n’est pas encore disponible sur les Machines que nous hébergeons.

## Connexion

1. Dans le tableau de bord : **Connexions**, **Statistiques**, Google Search Console. Sur votre ordinateur, `assistant connect search_console` permet aussi d’y accéder.
2. Gardez **Travail** ou choisissez **Perso**, puis appuyez sur **Connecter**.
3. Choisissez le compte Google avec lequel vous ouvrez Search Console, appuyez sur **Ouvrir Google**, puis autorisez l’accès.
4. Choisissez vos sites. Si Search Console dispose d’un domaine complet, ses différentes adresses en font partie et ne sont pas répertoriées séparément.

Si vous utilisez un navigateur sur l’ordinateur où se trouve la Machine, la connexion s’effectue automatiquement une fois l’accès autorisé. Sur votre téléphone ou un autre ordinateur, votre navigateur arrive sur une page qui ne s’ouvre pas. C’est normal : copiez l’adresse de cette page, revenez au tableau de bord et appuyez sur **Coller**. Vous avez fermé la page de Google ou êtes revenu trop tard ? La configuration est toujours en cours : appuyez sur **Rouvrir Google**.

Si un message indique que l’API Search Console est désactivée dans votre projet Google Cloud, appuyez sur **Ouvrir Google Cloud**. Connectez-vous avec le compte qui a créé votre application Google, appuyez sur **Activer**, attendez une minute, puis appuyez sur **Réessayer**. Si Google met fin à la connexion par la suite, Search Console vous demandera de vous reconnecter dans **Connexions**.

Pour suivre d’autres sites, ouvrez Search Console dans **Connexions**, puis **Détails**, et appuyez sur **Reconnecter**.

## Suppression

Dans le tableau de bord : **Connexions**, ouvrez Search Console, puis **Détails** et appuyez sur **Déconnecter**. Les identifiants de connexion sont supprimés de votre Machine. Les données déjà importées restent.
