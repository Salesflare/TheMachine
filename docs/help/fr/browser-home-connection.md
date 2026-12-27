---
title: La connexion Internet de votre domicile pour votre navigateur
area: troubleshooting
summary: Faites passer le navigateur de votre Machine hébergée par la connexion Internet de votre domicile avec Tailscale, pour que les sites acceptent vos connexions.
code: machine/setup/browser_login.py
site: Tailscale, Sign in to Tailscale, Use this exit node, Open it in Tailscale, Test it, Sign in again, Stop using it, Sign it out of Tailscale too
keywords: tailscale, exit node, home internet, ip address, cloudflare, linkedin
order: 4
translated: edc4c314a1a9e72f
---
Certains sites, comme LinkedIn, X et ceux qui utilisent une vérification Cloudflare, refusent les connexions depuis un navigateur hébergé dans le cloud. La page de configuration peut faire passer le navigateur de votre Machine hébergée par la connexion Internet de votre domicile avec Tailscale. C’est gratuit, cela prend environ 10 minutes et la plupart des étapes se font automatiquement.

## Configuration

1. Sur la page de configuration, sous le navigateur de votre Machine, sélectionnez **Tailscale**, puis cliquez sur **Se connecter à Tailscale**. Connectez-vous ou créez un compte gratuit.
2. Installez Tailscale sur un ordinateur chez vous qui reste allumé, puis connectez-vous avec le même compte. Pas un téléphone : il se met en veille.
3. Configurez cet ordinateur comme nœud de sortie. La page de configuration affiche le menu correspondant à son système. Sous Linux, exécutez `sudo tailscale set --advertise-exit-node`.
4. Cliquez sur **Ouvrir dans Tailscale** et autorisez l’opération : **Paramètres de la Machine**, **Modifier les paramètres de routage**, **Utiliser comme nœud de sortie**, **Enregistrer**. Dans le même menu, sélectionnez **Désactiver l’expiration des clés**.

La page de configuration coche automatiquement chaque étape. Avec un seul nœud de sortie, votre navigateur l’utilise immédiatement. S’il y en a plusieurs, sélectionnez-en un et cliquez sur **Utiliser ce nœud de sortie**.

## Vérifier le fonctionnement

Cliquez sur **Tester**. La page indique comment votre navigateur apparaît aux sites : votre ville et votre fournisseur d’accès à Internet.

## Si votre ordinateur à domicile est éteint

Votre navigateur passe alors directement par votre Machine, puis repasse par votre domicile dès que l’ordinateur est rallumé. Vous avez été déconnecté de Tailscale ? Cliquez sur **Se reconnecter**. Tailscale déconnecte les appareils au bout de 6 mois, sauf si l’expiration des clés est désactivée. La page de configuration affiche la date.

## Arrêter de l’utiliser

Cliquez sur **Arrêter de l’utiliser** pour repasser à une connexion directe. **Déconnecter aussi de Tailscale** déconnecte également le navigateur de votre Machine de Tailscale. La console d’administration de Tailscale l’indique alors comme **Expiré**. Vous pouvez le supprimer depuis cette console.
