---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 4fcf2949e0d3a5d2
---
## Para qué sirve

Inicia sesión con ChatGPT para que tu Machine lea y redacte con ChatGPT, usando tu propio plan. No entrenamos modelos de IA: las solicitudes van directamente a OpenAI, con tu cuenta y según sus condiciones.

## Iniciar sesión

En una Machine alojada, pulsa **Iniciar sesión con ChatGPT** en la página de configuración. ¿Has cerrado la sesión? Pulsa **Volver a conectar ChatGPT**.

**Paso 1.** Abre los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Abajo, activa «Permitir iniciar sesión con un código de dispositivo para Codex, Excel, PowerPoint y Word». Si ya está activado, ve al paso 2. ¿No aparece? Tienes un plan de trabajo. Consulta la sección de abajo.

**Paso 2.** Pulsa **Copiar código y abrir OpenAI** y pega allí el código. ¿Prefieres no usar ChatGPT? Pulsa **Usar otra opción**.

¿Sigues esperando después de un minuto? Vuelve a comprobar el interruptor en los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Si el código caduca, pulsa **Nuevo código**.

Si la página ofrece **Usar la IA incluida**, púlsalo para empezar sin iniciar sesión. La IA incluida funciona en Microsoft Azure OpenAI,. Las solicitudes también pueden procesarse fuera de la UE. El código sigue disponible en **Conectar también ChatGPT**: apruébalo y ChatGPT tomará el relevo. Si caduca, la IA incluida seguirá funcionando y podrás obtener un código nuevo.

En tu propio ordenador, ejecuta `openclaw models auth login` en un terminal.

## Planes de trabajo

En ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si sus miembros pueden iniciar sesión con un código. Mientras no lo permita, la página de OpenAI te pedirá que contactes con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o administrador del espacio de trabajo puede activarlo en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex and Work Local»).
3. Activa «Permitir que los miembros usen Codex localmente» (o «Permitir que los miembros usen Codex and Work localmente») y «Activar la autenticación con código de dispositivo para Codex CLI».

Después, introduce el código o pulsa **Nuevo código** si ha caducado. ¿No eres administrador? Envíale estos pasos. Mientras tanto, puedes empezar con **Usar la IA incluida** sin iniciar sesión, si aparece en tu página de configuración.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. En **Ajustes**, **Modelo** puedes ver cuánto has usado de cada límite y cuándo se restablece. El trabajo en segundo plano se pausa mucho antes de alcanzar un límite para dejar margen a tus propios chats. Cuando se alcanza un límite, la parte superior del panel indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Aprendizaje**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan sus instrucciones. Consulta [Habilidades](skills.md).

## Desconectarlo

Elige otro modelo en la página de configuración o, si usas tu propio ordenador, inicia sesión en otro proveedor del mismo modo. Para revocar el acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
