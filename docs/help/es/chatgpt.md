---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Get a new code, Try again, Use Included AI, Use Included AI instead
translated: 145ac64088278c43
---
## Para qué sirve

Inicia sesión con ChatGPT y tu Machine leerá y redactará con la IA de ChatGPT, usando tu propio plan. The Machine no tiene IA propia: las solicitudes van directamente a OpenAI, con tu cuenta y según sus condiciones.

## Iniciar sesión

En una Machine alojada, pulsa **Iniciar sesión con ChatGPT** en la página de configuración e introduce en ChatGPT el código que aparece. ¿Has cerrado sesión? Pulsa **Volver a conectar ChatGPT**.

¿El código ha caducado antes de que lo introdujeras o se ha agotado el tiempo para iniciar sesión? En el paso de IA puedes elegir **Usar la IA incluida** sin iniciar sesión, o **Reintentar** para obtener un código nuevo.

¿OpenAI rechaza el código? Abre los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security), desplázate hasta el final y activa el interruptor «Permitir el inicio de sesión con código de dispositivo para Codex, Excel, PowerPoint y Word». Después, vuelve a introducir el código.

¿No ves ese interruptor? Tienes un plan de trabajo. Consulta la sección siguiente.

En tu propio ordenador, ejecuta `openclaw models auth login` en un terminal.

## Planes de trabajo

En ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si sus miembros pueden iniciar sesión con un código. Hasta que lo permita, la página de OpenAI te pedirá que contactes con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o administrador del espacio de trabajo puede activar esta opción en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex y Work Local»).
3. Activa «Permitir que los miembros usen Codex localmente» (o «Permitir que los miembros usen Codex y Work localmente») y «Permitir la autenticación con código de dispositivo para Codex CLI».

Después, pulsa **Generar un código nuevo** en la página de configuración. ¿No eres administrador? Envíale estos pasos. Mientras tanto, pulsa **Usar la IA incluida** debajo del código (o **Usar la IA incluida** cuando haya caducado) para empezar sin iniciar sesión. Más adelante puedes cambiar a ChatGPT.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. En **Ajustes**, **Modelo** puedes ver cuánto has usado de cada límite y cuándo se restablece. El trabajo en segundo plano se pausa bastante antes de alcanzar un límite para dejar margen a tus propios chats. Cuando se alcanza un límite, la parte superior del panel indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Ajustes**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan sus instrucciones. Consulta [Habilidades](skills.md).

## Desconectar ChatGPT

Elige otro modelo en la página de configuración (o, en tu propio ordenador, inicia sesión en otro proveedor de la misma forma). Para quitarle el acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
