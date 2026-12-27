---
title: ChatGPT
area: connections
summary: Inicia sesión con ChatGPT para usar tu Machine con tu plan de ChatGPT e importar tus habilidades de ChatGPT.
covers: chatgpt
code: dashboard/shell-ai-signin.js, docs/models.md, docs/skills.md, machine/skills/core.py
site: Sign in with ChatGPT, Copy code and open OpenAI, New code, Use Included AI, Use something else, Connect ChatGPT too
translated: a844a614bc968985
---
## Para qué sirve

Inicia sesión con ChatGPT para que tu Machine lea y redacte con ChatGPT usando tu propio plan. No entrenamos modelos de IA: las solicitudes se envían directamente a OpenAI con tu cuenta y según sus condiciones.

## Iniciar sesión

En una Machine alojada, pulsa **Iniciar sesión con ChatGPT** en la página de configuración.

¿Has cerrado sesión más tarde? Pulsa **Volver a iniciar sesión** en la parte superior de Tareas o en el correo o mensaje de Telegram correspondiente. Todo ocurre en una sola ventana: pulsa **Copiar el código y abrir OpenAI**, pega allí el código y vuelve. Tu Machine hará una pregunta breve a ChatGPT y te dirá si funciona. Si el código caduca, pulsa **Obtener un código nuevo**. La sesión actual seguirá activa hasta que apruebes la nueva.

Si elegiste la IA incluida, sigue haciendo el trabajo. Pulsa **Usar tu ChatGPT** para cambiar.

La primera vez:

**Paso 1.** Abre los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Abajo, activa «Habilitar el inicio de sesión con código de dispositivo para Codex, Excel, PowerPoint y Word». Si ya está activado, ve al paso 2. ¿No aparece? Tienes un plan de trabajo: consulta más abajo.

**Paso 2.** Pulsa **Copiar el código y abrir OpenAI** y pega allí el código. Si más adelante OpenAI rechaza el código, en **¿OpenAI rechaza el código?** encontrarás los mismos ajustes. ¿Prefieres no usar ChatGPT? Pulsa **Usar otra opción**.

¿Sigue sin funcionar después de un minuto? Vuelve a comprobar el ajuste en los [ajustes de seguridad de ChatGPT](https://chatgpt.com/settings/security). Si el código caduca, pulsa **Nuevo código**.

Si la página ofrece **Usar la IA incluida**, pulsa para empezar sin iniciar sesión. La IA incluida funciona con Microsoft Azure OpenAI. Las solicitudes también pueden procesarse fuera de la UE. El código seguirá disponible en **Conectar también ChatGPT**: apruébalo y ChatGPT tomará el relevo. Si caduca, la IA incluida seguirá funcionando y podrás obtener un código nuevo.

En tu propio ordenador, pulsa **Continuar con ChatGPT** en **Ajustes**, **Modelo**. Si tu Machine usa OpenClaw allí, ejecuta `openclaw models auth login` en una terminal.

## Planes de trabajo

En ChatGPT Business, Enterprise o Edu, el espacio de trabajo decide si sus miembros pueden iniciar sesión con un código. Hasta que lo permita, la página de OpenAI te pedirá que contactes con el administrador del espacio de trabajo y el código de la página de configuración caducará.

El propietario o un administrador del espacio de trabajo puede activarlo en ChatGPT:

1. Abre [Ajustes del espacio de trabajo, Permisos y roles](https://chatgpt.com/admin/permissions).
2. Busca «Codex Local» (en algunos espacios de trabajo, «Codex and Work Local»).
3. Activa «Permitir que los miembros usen Codex localmente» (o «Permitir que los miembros usen Codex y Work localmente») y «Habilitar la autenticación con código de dispositivo para Codex CLI».

Después, introduce el código o pulsa **Nuevo código** si ha caducado. ¿No eres administrador? Envíale estos pasos. Mientras tanto, **Usar la IA incluida** te permite empezar sin iniciar sesión, si aparece en tu página de configuración.

## Límites de uso

Los planes de ChatGPT tienen un límite de 5 horas y otro semanal. **Ajustes**, **Modelo** muestra cuánto has usado de cada límite y cuándo se restablece. El trabajo en segundo plano se pausa bastante antes de alcanzar un límite para dejar margen para tus propios chats. Cuando se alcanza un límite, la parte superior del panel indica cuándo se restablece. Consulta [Modelo](model.md).

## Importar tus habilidades de ChatGPT

En **Aprendizaje**, **Habilidades**, pulsa **Importar**, elige **De ChatGPT** y pulsa **Buscar mis habilidades**. Solo se importan sus instrucciones. Consulta [Habilidades](skills.md).

## Eliminarlo

Elige otro modelo en la página de configuración o, si usas tu propio ordenador, inicia sesión con otro proveedor de la misma forma. Para revocar su acceso desde OpenAI, cierra la sesión en los ajustes de seguridad de ChatGPT.
