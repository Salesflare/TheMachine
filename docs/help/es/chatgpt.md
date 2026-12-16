---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: docs/models.md, docs/skills.md, skills.py
site: Sign in with ChatGPT, Reconnect ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: 7c5c7de48c449a5b
---
## Para qué sirve

Inicia sesión con ChatGPT y tu Machine leerá y redactará con ChatGPT usando tu propio plan. The Machine no tiene IA propia: las solicitudes van directamente a OpenAI, con tu cuenta y según sus condiciones.

## Iniciar sesión

En una Machine alojada, pulsa **Iniciar sesión con ChatGPT** en la página de configuración. ¿Has cerrado sesión después? Pulsa **Volver a conectar ChatGPT**.

**Paso 1.** Abre los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Al final de la página, activa «Permitir iniciar sesión con un código de dispositivo en Codex, Excel, PowerPoint y Word». Si ya está activado, ve al paso 2. ¿No lo ves? Tienes un plan de trabajo: consulta la sección de abajo.

**Paso 2.** Pulsa **Copiar código y abrir OpenAI** y pega allí el código. ¿Prefieres no usar ChatGPT? Pulsa **Usar otra opción**.

¿Sigues esperando después de más o menos un minuto? Vuelve a comprobar el interruptor en [Ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Si el código caduca, pulsa **Nuevo código**.

Si la página te ofrece **Usar la IA incluida**, púlsalo para empezar sin iniciar sesión. El código seguirá abierto en **Conectar también ChatGPT**: autorízalo y ChatGPT tomará el relevo. Si caduca, la IA incluida seguirá funcionando y podrás obtener un código nuevo.

En tu propio ordenador, ejecuta `openclaw models auth login` en un terminal.

## Planes de trabajo

En ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si los miembros pueden iniciar sesión con un código. Hasta que lo permita, la página de OpenAI te pedirá que te pongas en contacto con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o el administrador del espacio de trabajo puede activarlo en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex and Work Local»).
3. Activa «Permitir que los miembros usen Codex localmente» (o «Permitir que los miembros usen Codex and Work localmente») y «Activar la autenticación con código de dispositivo para Codex CLI».

Después, introduce el código o pulsa **Nuevo código** si ha caducado. ¿No eres administrador? Envíale estos pasos. Mientras tanto, **Usar la IA incluida** te permitirá empezar sin iniciar sesión, si aparece en tu página de configuración.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. En **Ajustes**, **Modelo** puedes ver cuánto has usado de cada uno y cuándo se restablecen. El trabajo en segundo plano se pausa bastante antes de alcanzar un límite para dejar margen para tus propios chats. Al alcanzar un límite, la parte superior del panel te indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Ajustes**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan sus instrucciones. Consulta [Habilidades](skills.md).

## Quitar ChatGPT

Elige otro modelo en la página de configuración (o, si usas tu propio ordenador, inicia sesión con otro proveedor del mismo modo). Para revocar el acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
