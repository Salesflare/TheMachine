---
title: Navega desde tu ordenador con la app de escritorio
area: troubleshooting
summary: Permite que el navegador de tu Machine alojada salga a Internet a través del ordenador donde se ejecuta la app de escritorio, para que los sitios vean tu propia conexión a Internet.
code: desktop/src/exit.rs, desktop/src/settings.rs
keywords: desktop app, exit node, home internet, office, ip address, linkedin, sign in, proxy
order: 5
translated: d70f93274f6f34f2
---
Algunos sitios, como LinkedIn, no permiten iniciar sesión desde un navegador en la nube. Si has iniciado sesión en la [app de escritorio](desktop-app.md), el navegador de tu Machine alojada podrá salir a Internet a través de ese ordenador. Así, los sitios verán la conexión a Internet de tu casa o de la oficina, no la de un centro de datos.

## Actívala

Esta función llegará a las Machines alojadas, pero aún no está disponible. Cuando tu Machine la tenga, estará activada de forma predeterminada. En **Ajustes** de la app de escritorio, el interruptor se llama **Deja que mi Machine navegue a través de este ordenador**. Desactívalo y el navegador de tu Machine volverá a salir directamente, de inmediato.

Mientras el navegador de tu Machine lo esté usando, el recuadro del robot y el icono de la app en la barra de menús o de tareas mostrarán **Tu Machine está navegando a través de este ordenador**.

## Qué tráfico pasa por ahí

Solo pasa el tráfico del navegador de tu Machine hacia sitios web: los puertos 80 y 443 de direcciones públicas de Internet. La app nunca se conecta a este ordenador, a tu red doméstica o de la oficina ni a otras direcciones privadas, y no abre ningún puerto en tu ordenador. El límite es de 4 MB/s de descarga, 1 MB/s de subida y 2 GB al día.

## Cuando el ordenador está apagado

El navegador de tu Machine saldrá directamente desde tu Machine y volverá a pasar por el ordenador cuando la app vuelva a ejecutarse.
